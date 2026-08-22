"""Token-counting helpers for LLM models.

Model names use the ``provider/name`` convention, e.g.
``google/gemini-2.5-flash``. Callers must pass the full ``provider/name``
form; ``gemini-2.5-flash`` alone is rejected so the correct provider is
unambiguous.
"""

from __future__ import annotations

from typing import Any

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # optional dependency
    pass

from google import genai

_client: genai.Client | None = None


def _get_client() -> genai.Client:
    """Return a lazily-created Gemini client (reads GEMINI_API_KEY at first use)."""
    global _client
    if _client is None:
        _client = genai.Client()
    return _client


def _parse_provider_name(model: str) -> tuple[str, str]:
    """Split ``provider/name`` into ``(provider, name)``, validating the form."""
    parts = model.split("/", 1)
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError(
            f"model must be in the form 'provider/name', got {model!r}; "
            "e.g. use 'google/gemini-2.5-flash' instead of 'gemini-2.5-flash'"
        )
    return parts[0], parts[1]


def _count_tokens_google(model_name: str, contents: Any) -> int:
    response = _get_client().models.count_tokens(model=model_name, contents=contents)
    return int(response.total_tokens)


def _count_tokens_openai(model_name: str, contents: Any) -> int:
    import tiktoken

    if isinstance(contents, str):
        texts = [contents]
    elif isinstance(contents, list):
        texts = []
        for item in contents:
            if isinstance(item, str):
                texts.append(item)
            elif isinstance(item, dict) and isinstance(item.get("content"), str):
                texts.append(item["content"])
    else:
        raise TypeError(f"unsupported contents type: {type(contents).__name__}")

    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        encoding = tiktoken.get_encoding("o200k_base")
    return sum(len(encoding.encode(text)) for text in texts)


def count_tokens(model: str, contents: Any) -> int:
    """Count tokens for ``contents`` on the given model.

    ``model`` must be in ``provider/name`` form, e.g. ``google/gemini-2.5-flash``.

    Supported providers:
      - ``google``: server-side count via the Gemini API
      - ``openai``: local BPE estimate via ``tiktoken``
    """
    provider, model_name = _parse_provider_name(model)
    if provider == "google":
        return _count_tokens_google(model_name, contents)
    if provider == "openai":
        return _count_tokens_openai(model_name, contents)
    raise NotImplementedError(f"unsupported provider: {provider!r}")
