from types import MappingProxyType

import pytest

import texty.syllables as syllables
from texty.syllables import (
    NUCLEI,
    ONSETS,
    RIME_TO_NUCLEUS,
    RIME_TONE_DISPLAY,
    RIME_WITH_TONE_SET,
    RIMES,
    RIMES_TONES,
    SYLLABLES,
    nuclei,
    onsets,
    rime_tone_display,
    rime_to_nucleus,
    rime_with_tone_set,
    rimes,
    rimes_tones,
    syllables as syllables_set,
)


def test_onsets() -> None:
    assert isinstance(ONSETS, tuple)
    assert len(ONSETS) == 27
    assert list(ONSETS) == onsets()
    assert ONSETS[-1] == "∅"


def test_nuclei() -> None:
    assert isinstance(NUCLEI, tuple)
    assert len(NUCLEI) == 20
    assert list(NUCLEI) == nuclei()


def test_rimes() -> None:
    assert isinstance(RIMES, tuple)
    assert len(RIMES) == 178
    assert list(RIMES) == rimes()


def test_rimes_tones() -> None:
    assert isinstance(RIMES_TONES, tuple)
    assert len(RIMES_TONES) == 804
    assert RIMES_TONES == tuple(rimes_tones())
    assert RIMES_TONES[0] == ("ac", "sắc")


def test_syllables() -> None:
    assert isinstance(SYLLABLES, frozenset)
    assert len(SYLLABLES) == 17899
    assert SYLLABLES == syllables_set()
    assert "đác" in SYLLABLES


def test_rime_with_tone_set() -> None:
    assert isinstance(RIME_WITH_TONE_SET, frozenset)
    assert len(RIME_WITH_TONE_SET) == 804
    assert RIME_WITH_TONE_SET == rime_with_tone_set()
    assert "iêng" in RIME_WITH_TONE_SET


def test_rime_tone_display_immutable() -> None:
    assert isinstance(RIME_TONE_DISPLAY, MappingProxyType)
    assert RIME_TONE_DISPLAY[("ac", "sắc")] == "ác"
    assert RIME_TONE_DISPLAY == rime_tone_display()
    with pytest.raises(TypeError):
        RIME_TONE_DISPLAY[("ac", "nặng")] = "x"  # type: ignore[index]


def test_rime_to_nucleus_immutable() -> None:
    assert isinstance(RIME_TO_NUCLEUS, MappingProxyType)
    assert RIME_TO_NUCLEUS["ac"] == "a"
    with pytest.raises(TypeError):
        RIME_TO_NUCLEUS["ac"] = "x"  # type: ignore[index]


def test_bound_after_first_access() -> None:
    assert "ONSETS" in dir(syllables)
    assert "RIMES_TONES" in dir(syllables)
