from .config import settings
from .syllables import (
    is_english_word,
    is_vietnamese_syllable,
    load_vietnamese_syllable_vocab,
    register_vietnamese_syllables,
)
from .tones import (
    convert_windows1252_to_utf8,
    word_to_telex,
    sentence_to_telex,
    normalize_word_tone_mark,
    is_valid_vietnamese_word,
    are_vowels_adjacent,
)
from .utils import normalize_tone_mark

__all__ = [
    "convert_windows1252_to_utf8",
    "word_to_telex",
    "sentence_to_telex",
    "normalize_word_tone_mark",
    "normalize_tone_mark",
    "is_valid_vietnamese_word",
    "are_vowels_adjacent",
    "is_english_word",
    "is_vietnamese_syllable",
    "load_vietnamese_syllable_vocab",
    "register_vietnamese_syllables",
    "settings",
]
