import pytest

from texty.llm import count_tokens
from texty.llm.utils import _parse_provider_name


def test_parse_provider_name() -> None:
    assert _parse_provider_name("google/gemini-2.5-flash") == ("google", "gemini-2.5-flash")
    assert _parse_provider_name("openai/gpt-4o") == ("openai", "gpt-4o")


def test_model_must_be_provider_name() -> None:
    with pytest.raises(ValueError):
        count_tokens("gemini-2.5-flash", "x")


def test_unsupported_provider() -> None:
    with pytest.raises(NotImplementedError):
        count_tokens("unknown/model", "x")


def test_count_tokens_openai() -> None:
    assert count_tokens("openai/gpt-4o", "Hello, world!") > 0
    assert count_tokens("openai/gpt-4o", [{"role": "user", "content": "Xin chào"}]) > 0


def test_top_level_reexport() -> None:
    from texty.llm.utils import count_tokens as inner

    assert count_tokens is inner
