# ── SSL FIX — must be first, before ANY import ───────────────────────────────
import ssl, os, urllib3, warnings

os.environ["PYTHONHTTPSVERIFY"] = "0"
os.environ["CURL_CA_BUNDLE"] = ""
os.environ["REQUESTS_CA_BUNDLE"] = ""
ssl._create_default_https_context = ssl._create_unverified_context
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

import requests as _requests
_orig = _requests.Session.request
def _patched(self, *args, **kwargs):
    kwargs["verify"] = False
    return _orig(self, *args, **kwargs)
_requests.Session.request = _patched
# ─────────────────────────────────────────────────────────────────────────────

import sys
import httpx
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.prompt import Prompt
from rich.rule import Rule
from rich.text import Text
from rich import box
from rich.table import Table

from tools.search import internet_search

load_dotenv()

console = Console()

# ── Load instructions.md ──────────────────────────────────────────────────────
def load_instructions() -> str:
    path = Path("instructions.md")
    if path.exists():
        return path.read_text(encoding="utf-8")
    return "You are a helpful YouTube script writing assistant."

# ── List skill names only — don't inject full content ────────────────────────
def list_skills() -> str:
    skills_dir = Path("skills")
    names = [f.parent.name for f in sorted(skills_dir.rglob("SKILL.md"))]
    return ", ".join(names) if names else "hook, outline, script"

# ── Build system prompt — SHORT and clean ─────────────────────────────────────
system_prompt = f"""
CRITICAL RULE: You MUST call internet_search tool BEFORE writing ANY content.
Do NOT write any script sections until you have called internet_search at least once.
Step 1: Call internet_search with the topic query.
Step 2: Wait for results.
Step 3: Then write the full script using HOOK, OUTLINE, FULL SCRIPT sections.

{load_instructions()}

Available skills: {list_skills()}
""".strip()

# ── Model ─────────────────────────────────────────────────────────────────────
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=httpx.Client(verify=False, timeout=60.0),
    http_async_client=httpx.AsyncClient(verify=False, timeout=60.0),
)

# ── Agent ─────────────────────────────────────────────────────────────────────
agent = create_react_agent(
    model=model,
    tools=[internet_search],
    prompt=system_prompt,
)

# ── CLI UI Helpers ────────────────────────────────────────────────────────────
def print_banner():
    console.print()
    console.print(Panel.fit(
        "[bold red]🎬  YT Script Writer Agent[/bold red]\n"
        "[dim]Powered by Groq (Llama 3.3 70B) + Tavily Search[/dim]\n"
        "[dim]MDA Pattern · Skills · Tools · Memory[/dim]",
        border_style="red",
        box=box.DOUBLE,
        padding=(1, 4),
    ))
    console.print()

def print_step(icon: str, label: str, detail: str = ""):
    text = Text()
    text.append(f" {icon} ", style="bold yellow")
    text.append(label, style="bold white")
    if detail:
        text.append(f"  {detail}", style="dim")
    console.print(text)

def print_section(title: str, content: str, color: str = "cyan"):
    console.print()
    console.print(Rule(f"[bold {color}]{title}[/bold {color}]", style=color))
    console.print(Markdown(content))

def print_tool_call(query: str):
    console.print(
        Panel(
            f"[bold green]🔍 Searching:[/bold green] [white]{query}[/white]",
            border_style="green",
            box=box.SIMPLE,
            padding=(0, 2),
        )
    )

def parse_and_display(full_text: str, topic: str):
    """Split output into HOOK / OUTLINE / FULL SCRIPT and display each nicely."""

    sections = {
        "HOOK":        ("🎣", "cyan"),
        "OUTLINE":     ("📋", "yellow"),
        "FULL SCRIPT": ("📝", "magenta"),
    }

    # Try to split by known headers
    remaining = full_text
    found_any = False

    for section_name, (icon, color) in sections.items():
        # Look for ## HOOK, **HOOK**, # HOOK etc.
        import re
        pattern = rf"(?:#{1,3}|[*_]{{2}})?\s*{section_name}\s*(?:#{1,3}|[*_]{{2}})?"
        match = re.search(pattern, remaining, re.IGNORECASE)
        if match:
            found_any = True
            after = remaining[match.end():].strip()

            # Find where next section starts
            next_match = None
            for other in sections:
                if other == section_name:
                    continue
                m = re.search(
                    rf"(?:#{1,3}|[*_]{{2}})?\s*{other}\s*(?:#{1,3}|[*_]{{2}})?",
                    after, re.IGNORECASE
                )
                if m and (next_match is None or m.start() < next_match.start()):
                    next_match = m

            chunk = after[:next_match.start()].strip() if next_match else after.strip()

            console.print()
            console.print(Panel(
                Markdown(chunk),
                title=f"[bold {color}]{icon}  {section_name}[/bold {color}]",
                border_style=color,
                box=box.ROUNDED,
                padding=(1, 2),
            ))

    # If no sections found, just print raw as markdown
    if not found_any:
        console.print()
        console.print(Panel(
            Markdown(full_text),
            title="[bold white]📄 Script Output[/bold white]",
            border_style="white",
            box=box.ROUNDED,
            padding=(1, 2),
        ))

def run_agent(topic: str):
    """Run agent and display output with rich CLI UI."""

    console.print()
    console.print(Panel(
        f"[bold white]Topic:[/bold white] [yellow]{topic}[/yellow]",
        border_style="yellow",
        box=box.SIMPLE,
        padding=(0, 2),
    ))
    console.print()

    full_output = ""
    current_step = None

    steps = {
        "agent":  ("🤖", "Agent thinking...",     "blue"),
        "tools":  ("🔍", "Searching the web...",  "green"),
    }

    with Progress(
        SpinnerColumn(spinner_name="dots", style="bold yellow"),
        TextColumn("[bold white]{task.description}"),
        TimeElapsedColumn(),
        console=console,
        transient=True,
    ) as progress:

        task = progress.add_task("Starting agent...", total=None)

        for chunk in agent.stream(
            {"messages": [("user", f"Write a full YouTube script for: {topic}")]},
            stream_mode="updates",
        ):
            for node, update in chunk.items():
                if not update:
                    continue

                # Update spinner label based on active node
                if node in steps:
                    icon, label, _ = steps[node]
                    progress.update(task, description=f"{icon}  {label}")

                if "messages" not in update:
                    continue

                for msg in update["messages"]:
                    if not hasattr(msg, "content") or not msg.content:
                        continue

                    # Show tool calls inline
                    if hasattr(msg, "tool_calls") and msg.tool_calls:
                        for tc in msg.tool_calls:
                            args = tc.get("args", {})
                            query = args.get("query", "")
                            if query:
                                progress.stop()
                                print_tool_call(query)
                                progress.start()

                    # Collect final text output
                    if isinstance(msg.content, str) and node == "agent":
                        full_output += msg.content

        progress.update(task, description="✅  Done!")

    # ── Display final output ──────────────────────────────────────────────────
    if full_output:
        parse_and_display(full_output, topic)

    # ── Summary footer ────────────────────────────────────────────────────────
    console.print()
    console.print(Rule(style="dim"))

    table = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="green")
    table.add_row("Topic",  topic)
    table.add_row("Model",  "Llama 3.3 70B (Groq)")
    table.add_row("Tools",  "Tavily Web Search")
    table.add_row("Skills", "Hook · Outline · Script")
    console.print(table)
    console.print()

# ── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print_banner()

    # Accept topic from CLI arg OR interactive prompt
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = Prompt.ask(
            "[bold yellow]🎬 Enter your video topic[/bold yellow]",
            default="How AI is changing jobs in India by 2030"
        )

    run_agent(topic)