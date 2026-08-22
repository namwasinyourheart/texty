"""Vietnamese syllable utilities.

Structured data accessors derived from the canonical SYLLABLES.jsonl database
(onsets, nuclei, rimes, rimes_with_tone, syllable whitelist) plus lazily
computed constants. Vocabulary lookups (Vietnamese / English word sets) live in
``texty.utils`` and are re-exported here for backward compatibility.
"""

from ..utils import (
    is_english_word,
    is_vietnamese_syllable,
    load_vietnamese_syllable_vocab,
    register_vietnamese_syllables,
)
from .struct import (
    default_syllable_db_path,
    load_syllable_db,
    nuclei,
    onsets,
    rime_tone_display,
    rime_to_nucleus,
    rime_with_tone_list,
    rime_with_tone_set,
    rimes,
    rimes_tones,
    syllables,
)

# Lazily-computed constants (see PEP 562 __getattr__ below): prebuilt immutable
# views of the canonical SYLLABLES.jsonl database. They are not listed in
# __all__ so that `from texty.syllables import *` does not force the computation.
_CONSTANT_NAMES = {
    "ONSETS",
    "NUCLEI",
    "RIMES",
    "RIMES_TONES",
    "SYLLABLES",
    "RIME_WITH_TONE_SET",
    "RIME_TONE_DISPLAY",
    "RIME_TO_NUCLEUS",
}


def __getattr__(name: str):
    """Lazily expose prebuilt constants on first attribute access."""
    if name in _CONSTANT_NAMES:
        from . import constants as _constants

        value = getattr(_constants, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "default_syllable_db_path",
    "is_english_word",
    "is_vietnamese_syllable",
    "load_syllable_db",
    "load_vietnamese_syllable_vocab",
    "nuclei",
    "onsets",
    "register_vietnamese_syllables",
    "rime_tone_display",
    "rime_to_nucleus",
    "rime_with_tone_list",
    "rime_with_tone_set",
    "rimes",
    "rimes_tones",
    "syllables",
]
