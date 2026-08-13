# ── MUST BE FIRST — before ANY other import ──────────────────────────────────
import ssl
import os
import urllib3

os.environ["PYTHONHTTPSVERIFY"] = "0"
os.environ["CURL_CA_BUNDLE"] = ""
os.environ["REQUESTS_CA_BUNDLE"] = ""

ssl._create_default_https_context = ssl._create_unverified_context
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# ─────────────────────────────────────────────────────────────────────────────

import httpx
from dotenv import load_dotenv

load_dotenv()


def test_env():
    print("\n🔍 Checking .env file...")
    groq_key   = os.getenv("GROQ_API_KEY", "")
    tavily_key = os.getenv("TAVILY_API_KEY", "")

    groq_ok   = groq_key.startswith("gsk_")
    tavily_ok = len(tavily_key) > 10

    print(f"  GROQ_API_KEY   → {'✅ Found' if groq_ok   else '❌ Missing'} ({groq_key[:10]}...)")
    print(f"  TAVILY_API_KEY → {'✅ Found' if tavily_ok else '❌ Missing'} ({tavily_key[:10]}...)")
    return groq_ok and tavily_ok


def test_groq():
    print("\n🔍 Testing GROQ API key...")
    try:
        import httpx
        from langchain_groq import ChatGroq

        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY"),
            http_client=httpx.Client(
                verify=False,                        # ← SSL bypass
                timeout=30.0,
            ),
            http_async_client=httpx.AsyncClient(
                verify=False,                        # ← async SSL bypass too
                timeout=30.0,
            ),
        )
        response = llm.invoke("Reply with exactly: GROQ_OK")
        print(f"✅ GROQ works! → {response.content.strip()}")
        return True

    except Exception as e:
        print(f"❌ GROQ failed: {e}")
        return False


def test_tavily():
    print("\n🔍 Testing TAVILY API key...")
    try:
        # Tavily uses requests internally — patch it globally
        import requests
        from requests.adapters import HTTPAdapter
        from urllib3.util.retry import Retry

        session = requests.Session()
        session.verify = False  # ← SSL bypass for requests

        # Monkey-patch requests.get/post so Tavily picks it up
        import requests
        _orig_request = requests.Session.request
        def _patched_request(self, *args, **kwargs):
            kwargs["verify"] = False
            return _orig_request(self, *args, **kwargs)
        requests.Session.request = _patched_request

        from tavily import TavilyClient
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        result = client.search("India AI trends 2025", max_results=1)

        title = result["results"][0]["title"]
        print(f"✅ TAVILY works! → {title[:60]}...")
        return True

    except Exception as e:
        print(f"❌ TAVILY failed: {e}")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("   API KEY TESTER — YT Script Agent")
    print("=" * 50)

    env_ok    = test_env()
    groq_ok   = test_groq()   if env_ok else False
    tavily_ok = test_tavily() if env_ok else False

    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(f"  .env loaded   : {'✅' if env_ok    else '❌'}")
    print(f"  Groq API      : {'✅' if groq_ok   else '❌'}")
    print(f"  Tavily API    : {'✅' if tavily_ok else '❌'}")
    print("=" * 50)

    if groq_ok and tavily_ok:
        print("\n🚀 All good! Proceed to Step 6.\n")
    else:
        print("\n⚠️  Fix above before running the agent.\n")