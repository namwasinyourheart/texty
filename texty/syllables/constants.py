"""Precomputed syllable-structure constants.

Mirror the `struct` accessors for the default SYLLABLES.jsonl database. This
module computes everything when it is first imported; the package `__init__`
loads it lazily (PEP 562) so a plain `import texty` stays cheap until the
constants are actually accessed. All values are immutable.
"""

from types import MappingProxyType
from typing import FrozenSet, Tuple

from . import struct

ONSETS: Tuple[str, ...] = tuple(struct.onsets())
NUCLEI: Tuple[str, ...] = tuple(struct.nuclei())
RIMES: Tuple[str, ...] = tuple(struct.rimes())
RIMES_TONES: Tuple[Tuple[str, str], ...] = tuple(struct.rimes_tones())
SYLLABLES: FrozenSet[str] = frozenset(struct.syllables())
RIME_WITH_TONE_SET: FrozenSet[str] = frozenset(struct.rime_with_tone_set())
RIME_TONE_DISPLAY = MappingProxyType(dict(struct.rime_tone_display()))
RIME_TO_NUCLEUS = MappingProxyType(dict(struct.rime_to_nucleus()))
