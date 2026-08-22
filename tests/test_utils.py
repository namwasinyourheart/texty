from pathlib import Path

import pytest

import texty
import texty.syllables
import texty.utils
from texty import is_vietnamese_syllable, normalize_tone_mark
from texty.utils import register_vietnamese_syllables


def test_top_level_reexports() -> None:
    assert texty.normalize_tone_mark is texty.utils.normalize_tone_mark
    assert texty.is_vietnamese_syllable is texty.utils.is_vietnamese_syllable


def test_syllables_backward_compat_reexports() -> None:
    assert texty.syllables.is_vietnamese_syllable is texty.utils.is_vietnamese_syllable
    assert texty.syllables.load_vietnamese_syllable_vocab is texty.utils.load_vietnamese_syllable_vocab


def test_normalize_tone_mark_moved_out_of_tones() -> None:
    with pytest.raises(ImportError):
        from texty.tones import normalize_tone_mark  # noqa: F401


def test_normalize_tone_mark() -> None:
    assert normalize_tone_mark("hoà khoá úy uý") == "hòa khóa úy úy"
    assert normalize_tone_mark("toà") == "tòa"
    assert normalize_tone_mark("") == ""


def test_is_vietnamese_syllable() -> None:
    assert is_vietnamese_syllable("hòa")
    assert is_vietnamese_syllable("HÒA")
    assert not is_vietnamese_syllable("xyzxyz")
    assert not is_vietnamese_syllable("")
    assert not is_vietnamese_syllable("   ")


def test_load_vocab_and_register(tmp_path: Path) -> None:
    vocab_path = tmp_path / "vocab.txt"
    vocab_path.write_text("Hòa\nkhóa\n\n", encoding="utf-8")
    loaded = texty.utils.load_vietnamese_syllable_vocab(str(vocab_path))
    assert loaded == {"hòa", "khóa"}
    assert is_vietnamese_syllable("khóa")

    register_vietnamese_syllables(["tòa", "TỎA"])
    assert is_vietnamese_syllable("tỏa")
