"""course_env.py - ONE shared environment/LLM helper for all six course notebooks.

Why this file exists
--------------------
Every notebook needs the same things: an LLM, optionally Tavily web search and
Redis. Instead of six copies of key-handling code, all notebooks do::

    from course_env import load_env, llm_chat, llm_available

and read ONE `.env` file that sits next to them. The LLM is Snowflake Cortex,
reached through its OpenAI-compatible Chat Completions endpoint - exactly how
DeepSeek Harness is configured (LLM_PROVIDER / LLM_BASE_URL / LLM_API_KEY /
LLM_MODEL).

Design rules
------------
* No third-party dependencies (stdlib only) so it imports on a clean kernel.
* Never prints a secret; `env_report()` shows only masked values.
* If the LLM is unreachable or not configured, `llm_available()` is False and
  the notebooks fall back to their clearly-labelled mocks.
"""
from __future__ import annotations

import json
import os
import pathlib
import urllib.error
import urllib.request
from typing import Dict, List, Optional

_SECRET_HINTS = ("KEY", "TOKEN", "PAT", "SECRET", "PASSWORD")


def _is_secret(name: str) -> bool:
    """True if an env var name looks like it holds a credential."""
    return any(h in name.upper() for h in _SECRET_HINTS)


def find_env_file(start: Optional[str] = None) -> Optional[pathlib.Path]:
    """Walk upward from `start` (default: cwd, then this file) looking for `.env`.

    Walking upward means the notebooks work whether Jupyter was launched from
    the course folder, a sub-folder, or the repo root.
    """
    seeds = [pathlib.Path(start or os.getcwd()).resolve(), pathlib.Path(__file__).resolve().parent]
    for seed in seeds:
        for folder in [seed, *seed.parents]:
            candidate = folder / ".env"
            if candidate.is_file():
                return candidate
    return None


def load_env(path: Optional[str] = None, override: bool = False) -> Dict[str, str]:
    """Parse the shared `.env` and export it into `os.environ`.

    Steps:
      1. Locate `.env` (or use `path`).
      2. Parse `KEY=VALUE` lines, skipping comments/blank lines, stripping quotes.
      3. Put each pair in `os.environ` (an already-set variable wins unless
         `override=True`).
      4. Add OpenAI-SDK aliases (OPENAI_API_KEY / OPENAI_BASE_URL) derived from
         LLM_*, so any library that speaks "OpenAI" (openai, langchain-openai)
         transparently talks to Snowflake Cortex instead.

    Returns the parsed values with secrets masked (safe to print).
    """
    env_path = pathlib.Path(path) if path else find_env_file()
    loaded: Dict[str, str] = {}
    if env_path and env_path.is_file():
        for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key, value = key.strip(), value.strip().strip('"').strip("'")
            if override or key not in os.environ:
                os.environ[key] = value
            loaded[key] = value
    # OpenAI-compatible aliases: same Snowflake credentials, library-friendly names.
    if os.getenv("LLM_API_KEY"):
        os.environ.setdefault("OPENAI_API_KEY", os.environ["LLM_API_KEY"])
    if os.getenv("LLM_BASE_URL"):
        os.environ.setdefault("OPENAI_BASE_URL", os.environ["LLM_BASE_URL"])
        os.environ.setdefault("OPENAI_API_BASE", os.environ["LLM_BASE_URL"])
    return {k: ("<set>" if _is_secret(k) and v else v) for k, v in loaded.items()}


def llm_model() -> str:
    """The Cortex model id to call (LLM_MODEL, default claude-sonnet-4-5)."""
    return os.getenv("LLM_MODEL", "claude-sonnet-4-5")


def llm_available() -> bool:
    """True when both LLM_BASE_URL and LLM_API_KEY are configured."""
    return bool(os.getenv("LLM_BASE_URL") and os.getenv("LLM_API_KEY"))


def llm_chat(
    messages: List[Dict[str, str]],
    temperature: float = 0.0,
    max_tokens: int = 512,
    model: Optional[str] = None,
    timeout: int = 90,
) -> str:
    """Call Snowflake Cortex Chat Completions and return the assistant text.

    This is a plain HTTPS POST to `{LLM_BASE_URL}/chat/completions` with
    `Authorization: Bearer <PAT>` - the same OpenAI-compatible wire format the
    harness uses, so there is nothing Snowflake-specific to learn.

    Raises RuntimeError (with the server message) on any HTTP/network failure so
    callers can decide to fall back to a mock.
    """
    if not llm_available():
        raise RuntimeError("LLM not configured: set LLM_BASE_URL and LLM_API_KEY in .env")
    url = os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions"
    body = json.dumps(
        {
            "model": model or llm_model(),
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {os.environ['LLM_API_KEY']}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Cortex HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:300]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Cortex unreachable: {exc.reason}") from exc
    return data["choices"][0]["message"]["content"]


_READY_CACHE: Dict[str, object] = {}


def llm_ready(verbose: bool = True, force: bool = False) -> bool:
    """True only if Snowflake Cortex is configured AND answers a 1-token ping.

    `llm_available()` just checks that settings exist; a revoked/expired PAT
    would still pass it and every later call would crash. `llm_ready()` makes
    ONE tiny request, caches the verdict for the kernel's lifetime, and prints a
    one-line reason on failure. Notebooks branch on this:

        USE_LIVE_LLM = llm_ready()      # live Snowflake Cortex, or labelled mock

    so a notebook always runs top-to-bottom, with or without a valid token.
    """
    if not force and "ok" in _READY_CACHE:
        return bool(_READY_CACHE["ok"])
    if not llm_available():
        _READY_CACHE.update(ok=False, why="LLM_BASE_URL / LLM_API_KEY not set")
    else:
        try:
            llm_chat([{"role": "user", "content": "ping"}], max_tokens=5, timeout=30)
            _READY_CACHE.update(ok=True, why="ok")
        except Exception as exc:  # network, 401 expired/invalid PAT, bad model id...
            _READY_CACHE.update(ok=False, why=str(exc).replace("\n", " ")[:160])
    if verbose:
        if _READY_CACHE["ok"]:
            print(f"LLM ready: Snowflake Cortex model={llm_model()}")
        else:
            print(f"LLM NOT ready -> using clearly-labelled MOCK fallbacks. Reason: {_READY_CACHE['why']}")
            print("Fix: put a valid Snowflake PAT in LLM_API_KEY inside the shared .env, then re-run.")
    return bool(_READY_CACHE["ok"])


def openai_settings() -> Dict[str, str]:
    """api_key / base_url / model for libs that take OpenAI-style settings.

    Example (langchain-openai):
        ChatOpenAI(**{"api_key": s["api_key"], "base_url": s["base_url"], "model": s["model"]})
    """
    return {
        "api_key": os.getenv("LLM_API_KEY", ""),
        "base_url": os.getenv("LLM_BASE_URL", ""),
        "model": llm_model(),
    }


def make_openai_client():
    """Return an `openai.OpenAI` client pointed at Snowflake Cortex, or None.

    Useful for notebooks that want the official SDK (tool calling, streaming).
    Returns None when the `openai` package is missing or the LLM is unconfigured.
    """
    if not llm_available():
        return None
    try:
        from openai import OpenAI
    except ImportError:
        return None
    return OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])


def env_report() -> None:
    """Print which shared settings are active (secrets are never shown)."""
    path = find_env_file()
    print(f".env file : {path if path else 'NOT FOUND (using process env / mocks)'}")
    print(f"LLM       : {'Snowflake Cortex  model=' + llm_model() if llm_available() else 'not configured -> mock fallbacks'}")
    print(f"Tavily    : {'configured' if os.getenv('TAVILY_API_KEY') else 'not set -> mock web search'}")
    print(f"Redis     : {os.getenv('REDIS_URL', 'not set -> fakeredis fallback')}")
