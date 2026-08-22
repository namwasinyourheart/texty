"""Utility functions that compose lower-level texty modules.

Vocabulary lookups (Vietnamese syllable / English word dictionaries) plus
convenience text helpers such as tone-mark normalization.
"""

import re
from pathlib import Path
from typing import Iterable, Set

from .config import settings
from .tones import normalize_word_tone_mark

try:
    import nltk
    from nltk.corpus import words as nltk_words
except ImportError:  # pragma: no cover - optional dependency
    nltk = None
    nltk_words = None

_VIETNAMESE_SYLLABLES: Set[str] = set()
_ENGLISH_WORDS: Set[str] = set()
_VIETNAMESE_PATTERN = re.compile(r"[a-zA-ZÀ-ỹđĐ]+")


def _ensure_english_corpus() -> None:
    if _ENGLISH_WORDS:
        return
    if nltk is None or nltk_words is None:
        raise ImportError("nltk is required for English word lookup. Install texty with the 'english' extra or add nltk to your environment.")
    nltk.download("words", quiet=True)
    _ENGLISH_WORDS.update(word.lower() for word in nltk_words.words())


def load_vietnamese_syllable_vocab(path: str) -> Set[str]:
    """Read a UTF-8 Vietnamese syllable dictionary and cache it for lookups."""
    text = Path(path).read_text(encoding="utf-8")
    vocab: Set[str] = set()
    for line in text.splitlines():
        line = line.strip().lower()
        if not line:
            continue
        for token in _VIETNAMESE_PATTERN.findall(line):
            vocab.add(token)
    _VIETNAMESE_SYLLABLES.clear()
    _VIETNAMESE_SYLLABLES.update(vocab)
    return _VIETNAMESE_SYLLABLES


def register_vietnamese_syllables(syllables: Iterable[str]) -> None:
    """Add a collection of syllables to the cached Vietnamese vocabulary."""
    normalized = {s.strip().lower() for s in syllables if s and s.strip()}
    _VIETNAMESE_SYLLABLES.update(normalized)


def is_vietnamese_syllable(word: str) -> bool:
    """Return True if the word exists in the Vietnamese unigram vocabulary."""
    normalized = word.strip().lower()
    if not normalized:
        return False
    return normalized in _VIETNAMESE_SYLLABLES


def is_english_word(word: str) -> bool:
    """Return True if the word appears in NLTK's English corpus."""
    _ensure_english_corpus()
    return bool(word.strip()) and word.lower() in _ENGLISH_WORDS


def normalize_tone_mark(sentence: str) -> str:
    """Normalize tone mark positions for all words in a Vietnamese sentence."""
    words = sentence.split()
    for index, word in enumerate(words):
        words[index] = normalize_word_tone_mark(word)
    return ' '.join(words)


def _bootstrap_vietnamese_vocab() -> None:
    vocab_path = settings.vietnamese_syllable_vocab_path
    if vocab_path is None:
        return
    try:
        load_vietnamese_syllable_vocab(str(vocab_path))
    except FileNotFoundError:
        # silently ignore if path is missing to keep import lightweight
        return


_bootstrap_vietnamese_vocab()

__all__ = [
    "is_english_word",
    "is_vietnamese_syllable",
    "load_vietnamese_syllable_vocab",
    "normalize_tone_mark",
    "register_vietnamese_syllables",
]


if __name__ == "__main__":
    print(normalize_tone_mark("hoà khoá úy uý"))
