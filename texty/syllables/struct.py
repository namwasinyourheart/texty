"""Structured accessors derived from the canonical SYLLABLES.jsonl database.

SYLLABLES.jsonl is the single source of truth for the Vietnamese syllable
structure used by texty: each record carries `syllable, onset, group, rime,
rime_with_tone, tone, vowel_type, glide, nucleus, coda, rime_id`. Every other
artifact (the rime-with-tone catalog, the onset list, the nucleus inventory and
the syllable whitelist) is a projection of it, computed here on demand.

The path is configurable via `settings.vietnamese_syllable_db_path` (env
`TEXTY_VIETNAMESE_SYLLABLE_DB_PATH`) or an explicit `path` argument.
"""

from __future__ import annotations

import json
import unicodedata
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from ..config import settings

# Empty onset is rendered as this token (matches the ONSETS.txt convention).
_ONSET_EMPTY = "∅"

# Canonical nucleus display-label order (mirrors the old NUCLEI.txt so that
# reports keep a stable ordering; the `nucleus` field already stores the
# annotated display labels such as "iê (ia)").
_NUCLEUS_CANONICAL_ORDER: Tuple[str, ...] = (
    "a",
    "ă",
    "â",
    "e",
    "ê",
    "i",
    "o",
    "ô",
    "ơ",
    "u",
    "ư",
    "y",
    "ia",
    "ya (ia)",
    "iê (ia)",
    "yê (ia)",
    "ua",
    "ưa",
    "uô (ua)",
    "ươ (ưa)",
)


def default_syllable_db_path() -> Optional[Path]:
    """Path of the canonical SYLLABLES.jsonl (None if not configured)."""
    return settings.vietnamese_syllable_db_path


@lru_cache(maxsize=4)
def load_syllable_db(path: Optional[Path] = None) -> List[Dict[str, object]]:
    """Load SYLLABLES.jsonl records in file order (id 1..N). Cached."""
    resolved = Path(path) if path is not None else default_syllable_db_path()
    if resolved is None:
        raise ValueError(
            "No SYLLABLES.jsonl path configured "
            "(set TEXTY_VIETNAMESE_SYLLABLE_DB_PATH or pass a path)"
        )
    records: List[Dict[str, object]] = []
    with resolved.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            records.append(json.loads(line))
    if not records:
        raise ValueError(f"No records found in {resolved}")
    return records


def onsets(path: Optional[Path] = None) -> List[str]:
    """27 onsets in first-appearance order; the empty onset is '∅'."""
    seen: Set[str] = set()
    out: List[str] = []
    for record in load_syllable_db(path):
        token = record.get("onset") or _ONSET_EMPTY
        if token not in seen:
            seen.add(token)
            out.append(token)
    return out


def nuclei(path: Optional[Path] = None) -> List[str]:
    """Distinct nucleus display labels in canonical order."""
    present = {record.get("nucleus") for record in load_syllable_db(path) if record.get("nucleus")}
    return [label for label in _NUCLEUS_CANONICAL_ORDER if label in present]


def syllables(path: Optional[Path] = None) -> Set[str]:
    """Lowercase NFKC syllable whitelist set (mirrors vocab-file normalization)."""
    return {
        unicodedata.normalize("NFKC", record.get("syllable", "")).lower()
        for record in load_syllable_db(path)
        if record.get("syllable")
    }


def rimes(path: Optional[Path] = None) -> List[str]:
    """Dedup rimes in catalog (rime_id) order."""
    seen: Set[str] = set()
    out: List[str] = []
    for record in load_syllable_db(path):
        rime = record.get("rime")
        if not rime or rime in seen:
            continue
        seen.add(rime)
        out.append(rime)
    return out


def rimes_tones(path: Optional[Path] = None) -> List[Tuple[str, str]]:
    """(rime, tone) pairs, dedup by rime_id, in catalog order."""
    seen: Set[int] = set()
    out: List[Tuple[str, str]] = []
    for record in load_syllable_db(path):
        rime_id = record.get("rime_id")
        rime = record.get("rime")
        tone = record.get("tone")
        if not rime or not tone or rime_id in seen:
            continue
        seen.add(rime_id)
        out.append((rime, tone))
    return out


def rime_with_tone_list(path: Optional[Path] = None) -> List[str]:
    """NFC-normalized rime_with_tone labels in catalog (rime_id) order, deduped."""
    seen: Set[str] = set()
    out: List[str] = []
    for record in load_syllable_db(path):
        label = unicodedata.normalize("NFC", record.get("rime_with_tone", ""))
        if not label or label in seen:
            continue
        seen.add(label)
        out.append(label)
    return out


def rime_with_tone_set(path: Optional[Path] = None) -> Set[str]:
    """NFC-normalized rime_with_tone labels present in the catalog."""
    return set(rime_with_tone_list(path))


def rime_tone_display(path: Optional[Path] = None) -> Dict[Tuple[str, str], str]:
    """Map (rime, tone) -> rime_with_tone display label."""
    out: Dict[Tuple[str, str], str] = {}
    for record in load_syllable_db(path):
        rime = record.get("rime")
        tone = record.get("tone")
        rwt = record.get("rime_with_tone")
        if rime and tone and rwt:
            out.setdefault((rime, tone), rwt)
    return out


def rime_to_nucleus(path: Optional[Path] = None) -> Dict[str, str]:
    """Map rime -> nucleus display label (first occurrence wins)."""
    out: Dict[str, str] = {}
    for record in load_syllable_db(path):
        rime = record.get("rime")
        nucleus = record.get("nucleus")
        if rime and nucleus:
            out.setdefault(rime, nucleus)
    return out
