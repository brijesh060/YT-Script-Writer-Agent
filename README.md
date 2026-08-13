# 🎬 YT Script Writer Agent

> **Generate viral YouTube scripts automatically using AI** — powered by Groq, LangGraph, and Tavily Search. Built on the Managed Deep Agents (MDA) pattern with Skills, Tools, Memory, and Instructions as separate modules.

**100% Free Stack** | **LangGraph + Groq Llama 3.3 70B** | **Real Web Research**

---

## 📑 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Project Structure](#project-structure)
- [Quick Start Guide](#quick-start-guide)
- [Step-by-Step Setup](#step-by-step-setup)
- [How to Run](#how-to-run)
- [Understanding MDA Pattern](#understanding-mda-pattern)
- [Technology Stack](#technology-stack)
- [Output Preview](#output-preview)
- [Network & SSL Issues](#network--ssl-issues)
- [Roadmap](#roadmap)
- [Contributing & License](#contributing--license)

---

## Overview

This CLI-based AI agent automates YouTube script creation using the **Managed Deep Agents (MDA)** architectural pattern. It researches current topics via web search, then generates engaging video scripts with:

- **Hook** — Attention-grabbing opening (Grenade → Agitate → Promise)
- **Outline** — Retention-optimized structure with viewer engagement points
- **Full Script** — Word-for-word script with human tone and B-roll directions

**Inspiration**: Built following the MDA architecture by [@casparb](https://github.com/casparb/mda-examples/tree/main/python/social-post-assistant)

---

## Key Features

| Feature | Description |
|---------|-------------|
| 🔍 **Real Web Research** | Tavily search fetches current facts and real-time data before writing |
| 🎣 **Viral Hook Generation** | Uses Grenade → Agitate → Promise framework for maximum engagement |
| 📋 **Smart Outline** | Retention-optimized structure engineered around viewer drop-off points |
| 📝 **Complete Scripts** | Human-tone, story-driven scripts with B-roll directions included |
| 🖥️ **Beautiful CLI UI** | Rich formatting with spinners, panels, colors, and progress indicators |
| 🆓 **100% Free** | Uses Groq free tier + Tavily free tier (no credit card required) |
| 🧠 **Modular Design** | Separate Skills, Tools, Memory, and Instructions for easy customization |

---

## Project Structure

```
yt-script-agent/
├── agent.py                    # Main agent orchestration (LangGraph + CLI UI)
├── instructions.md             # Agent identity & system prompt (always loaded)
├── test_keys.py               # API key validation utility
├── pyproject.toml             # Project metadata & dependencies
├── README.md                  # This file
│
├── tools/
│   ├── __init__.py
│   └── search.py              # Tavily web search tool implementation
│
└── skills/
    ├── hook/
    │   └── SKILL.md           # Hook writing methodology & prompts
    ├── outline/
    │   └── SKILL.md           # Outline structure & retention tactics
    └── script/
        └── SKILL.md           # Full script writing guidelines
```

---

## Understanding MDA Pattern

The **Managed Deep Agents** pattern separates concerns into distinct modules:

```
┌─────────────────────────────────────┐
│  WHO is the agent?                  │
│  → instructions.md (always loaded)  │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│  WHAT does the agent know?          │
│  → skills/*/SKILL.md (on demand)    │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│  HOW does the agent reach outside?  │
│  → tools/search.py (Tavily)         │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│  WHERE does it all come together?   │
│  → agent.py (LangGraph wiring)      │
└─────────────────────────────────────┘
```

---

## Quick Start Guide

### Prerequisites

- **Python** 3.12 or higher
- **Git** (for cloning the repository)
- **API Keys** (free):
  - Groq API key: https://console.groq.com
  - Tavily API key: https://app.tavily.com

---

## Step-by-Step Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/yt-script-agent.git
cd yt-script-agent
```

### Step 2: Install Package Manager `uv`

`uv` is a fast, modern Python package manager. Install it based on your OS:

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Verify installation:**
```bash
uv --version
```

### Step 3: Create Virtual Environment

A virtual environment isolates project dependencies from your system Python.

```bash
# Create virtual environment
uv venv

# Activate it
# On Windows (PowerShell):
.venv\Scripts\activate

# On Windows (Command Prompt):
.venv\Scripts\activate.bat

# On macOS/Linux:
source .venv/bin/activate
```

You should see `(.venv)` prefix in your terminal prompt.

### Step 4: Install Dependencies

```bash
uv sync
```

This installs all required packages listed in `pyproject.toml`:
- langchain-groq, langgraph (LLM & orchestration)
- tavily-python (web search)
- rich (CLI formatting)
- python-dotenv (environment variables)
- And others...

### Step 5: Get Free API Keys

#### Groq API Key:
1. Visit https://console.groq.com
2. Sign up (free, no credit card needed)
3. Navigate to **API Keys** section
4. Generate a new API key
5. Copy and save it securely

#### Tavily API Key:
1. Visit https://app.tavily.com
2. Sign up for free
3. Go to **API Keys** section
4. Copy your API key
5. Free tier includes 1000 searches/month

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory:

```bash
# Windows (PowerShell)
New-Item -Name ".env" -ItemType File

# macOS/Linux
touch .env
```

Add your API keys to `.env`:

```env
GROQ_API_KEY=your_actual_groq_key_here
TAVILY_API_KEY=your_actual_tavily_key_here
```

⚠️ **Security Note**: Never commit `.env` to version control. It's already in `.gitignore`.

### Step 7: Validate API Keys

Test that your API keys work correctly:

```bash
python test_keys.py
```

**Expected output:**
```
✅ GROQ works!
✅ TAVILY works!
🚀 All good! Proceed to run the agent.
```

If you see errors, check that:
- API keys are correct and copied exactly
- `.env` file is in the project root
- You have internet connection
- Keys are not expired

---

## How to Run

### Mode 1: With Topic as Command Argument

```bash
python agent.py "GTA 6 release date and gameplay features explained"
```

The agent will immediately start researching and generating the script.

### Mode 2: Interactive Mode

```bash
python agent.py
```

The agent will prompt you to enter a topic interactively.

### What Happens Next:

1. **Searching** — Agent searches the web for current information (~5-10 seconds)
2. **Generating Hook** — Creates attention-grabbing opening
3. **Building Outline** — Structures content for retention
4. **Writing Script** — Generates complete word-for-word script
5. **Display** — Shows all outputs in beautiful formatted panels

---

## Output Preview

When you run the agent, you'll see output like this:

```
╔═══════════════════════════════════════════════════════╗
║ 🎬 YT Script Writer Agent                             ║
║ Powered by Groq (Llama 3.3 70B) + Tavily Search      ║
║ MDA Pattern · Skills · Tools · Memory                 ║
╚═══════════════════════════════════════════════════════╝

Topic: GTA 6 release date gameplay features

⠸ 🔍 Searching the web... [████████░░] 0:00:04

┌─ 🔍 Research Results ──────────────────────────────┐
│ Found 5 relevant sources about GTA 6                │
└────────────────────────────────────────────────────┘

╭──── 🎣 VIRAL HOOK ────────────────────────────────╮
│ Rockstar just dropped something that has the      │
│ entire gaming community losing their minds...     │
│ [Hook continues with attention-grabbing content]  │
╰───────────────────────────────────────────────────╯

╭──── 📋 CONTENT OUTLINE ───────────────────────────╮
│ ▸ Hook — Why This Matters (0:00-0:15)             │
│ ▸ Section 1 — Release Details (0:15-1:00)        │
│ ▸ Section 2 — Gameplay Features (1:00-2:30)      │
│ ▸ Section 3 — Story & Characters (2:30-3:45)    │
│ ▸ Outro — Call to Action (3:45-4:00)             │
╰───────────────────────────────────────────────────╯

╭──── 📝 FULL SCRIPT ───────────────────────────────╮
│ ## OPENING                                         │
│ [00:00-00:15]                                      │
│ *Camera opens on gameplay footage montage*        │
│                                                   │
│ Hey everyone, it's [YourName], and today I'm    │
│ covering everything we know about GTA 6...       │
│ [Full script continues...]                        │
╰───────────────────────────────────────────────────╯
```

---

## Technology Stack

| Component | Technology | Purpose | Cost |
|-----------|-----------|---------|------|
| **LLM** | Groq (Llama 3.3 70B) | Language model for content generation | Free tier |
| **Agent Orchestration** | LangGraph | Workflow management & state | Open source |
| **Web Search** | Tavily API | Real-time research & fact-finding | Free tier (1000/mo) |
| **CLI UI** | Rich | Beautiful terminal formatting | Open source |
| **Package Manager** | uv | Fast Python dependency management | Open source |
| **Environment** | Python-dotenv | API key management | Open source |

### Full Dependencies List:

```toml
[project]
name = "yt-script-agent"
requires-python = ">=3.12"
dependencies = [
    "deepagents>=0.7.5",           # MDA framework
    "langchain-groq>=1.1.3",       # Groq integration
    "langgraph>=1.2.11",           # Agent orchestration
    "langgraph-cli[inmem]>=0.4.31", # CLI tools
    "python-dotenv>=1.2.2",        # Environment variables
    "rich>=15.0.0",                # Terminal UI
    "streamlit>=1.61.1",           # (Optional) Web UI
    "tavily-python>=0.7.27",       # Web search
]
```

---

## How It Works (Detailed Flow)

```
┌─────────────────────────┐
│   User Input: Topic     │
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│  Load instructions.md   │ ← Defines agent personality & system prompt
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│   List Skill Names      │ ← hook, outline, script (not full content)
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│  Call internet_search() │ ← Tavily fetches real-time web data
└────────────┬────────────┘
             ↓
┌─────────────────────────┐
│  LLM Reasoning (Groq)   │ ← Llama 3.3 70B processes everything
└────────────┬────────────┘
             ↓
┌─────────────────────────────────────────┐
│  Generate:                              │
│  • HOOK (attention-grabber)             │
│  • OUTLINE (structure + retention)      │
│  • FULL SCRIPT (word-for-word copy)     │
└────────────┬────────────────────────────┘
             ↓
┌─────────────────────────┐
│  Rich CLI Display       │ ← Format & show panels
└─────────────────────────┘
```

---

## Network & SSL Issues

### For Corporate Network Users

If you're behind a corporate firewall/proxy, the agent automatically applies SSL patches in `agent.py`:

```python
# Disables SSL verification (safe for internal use)
ssl._create_default_https_context = ssl._create_unverified_context

# Patches requests library for Tavily
_requests.Session.request = _patched

# Patches httpx for Groq
httpx_client = httpx.Client(verify=False)
```

**This is already configured** — no additional setup needed.

---

## Roadmap

Future enhancements planned for this project:

- [ ] **Memory System** — Save past topics and research to avoid duplication
- [ ] **Fact-Checker Agent** — Subagent to validate statistics before output
- [ ] **Web UI** — Streamlit interface for non-technical users
- [ ] **Export Formats** — Save scripts as `.txt`, `.docx`, `.md`
- [ ] **Multi-Language** — Support Hindi, Gujarati, Spanish, etc.
- [ ] **Visual Debugging** — LangGraph Studio integration
- [ ] **Auto-B-Roll Suggestions** — AI-generated stock footage recommendations
- [ ] **Analytics** — Track script engagement metrics

---

## Contributing & License

### Contributing

We welcome contributions! Here's how:

1. **Fork** the repository
2. **Create a branch** for your feature (`git checkout -b feature/amazing-feature`)
3. **Make changes** and test thoroughly
4. **Commit** with clear messages
5. **Push** to your fork
6. **Open a Pull Request** with description

For major changes, please open an **Issue** first to discuss.

### License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) file for details.

---

## Author & Attribution

**Created by**: Brijesh

**Purpose**: Learning project to understand the Managed Deep Agents (MDA) pattern with LangGraph

**Inspiration**: [@casparb's MDA Examples](https://github.com/casparb/mda-examples)

> *"The best way to learn agentic AI is to build something real."*

---

## Support

If you encounter issues:

1. **Check the API Keys** — Run `python test_keys.py`
2. **Review the .env File** — Ensure it's in project root with correct keys
3. **Check Internet Connection** — Required for Tavily search
4. **Python Version** — Ensure Python 3.12+
5. **Virtual Environment** — Make sure it's activated (see `.venv` in terminal)

For bugs or questions, open an [Issue](https://github.com/YOUR_USERNAME/yt-script-agent/issues)

---

**Last Updated**: August 2026 | **Status**: Active Development ✨