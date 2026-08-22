import json
from pathlib import Path

import pytest

from texty.syllables import (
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

EXPECTED_ONSETS = [
    "đ", "k", "qu", "c", "v", "nh", "h", "th", "n", "s", "l",
    "ch", "tr", "b", "t", "d", "gi", "ph", "m", "kh", "ngh", "ng",
    "r", "x", "gh", "g", "∅",
]

EXPECTED_NUCLEI = [
    "a", "ă", "â", "e", "ê", "i", "o", "ô", "ơ", "u", "ư", "y",
    "ia", "ya (ia)", "iê (ia)", "yê (ia)", "ua", "ưa", "uô (ua)", "ươ (ưa)",
]


def test_default_path_points_to_syllables_jsonl() -> None:
    path = default_syllable_db_path()
    assert path is not None
    assert Path(path).name == "SYLLABLES.jsonl"


def test_load_syllable_db_full() -> None:
    records = load_syllable_db()
    assert len(records) == 17899
    assert records[0]["id"] == 1
    assert records[0]["rime_id"] == 1


def test_onsets() -> None:
    result = onsets()
    assert len(result) == 27
    assert result == EXPECTED_ONSETS


def test_nuclei_canonical_order() -> None:
    result = nuclei()
    assert len(result) == 20
    assert result == EXPECTED_NUCLEI


def test_syllables_whitelist() -> None:
    result = syllables()
    assert len(result) == 17899
    assert "đác" in result
    assert all(value == value.lower() for value in result)


def test_rimes_dedup() -> None:
    result = rimes()
    assert len(result) == 178
    assert len(set(result)) == len(result)


def test_rimes_tones() -> None:
    result = rimes_tones()
    assert len(result) == 804
    assert len(set(result)) == len(result)
    assert result[0] == ("ac", "sắc")


def test_rime_with_tone_list_ordered() -> None:
    result = rime_with_tone_list()
    assert len(result) == 804
    assert len(set(result)) == len(result)
    assert result[0] == "ác"
    assert set(result) == rime_with_tone_set()
    assert "iêng" in result
    assert "yêu" in result


def test_rime_with_tone_set_gi_qu_forms() -> None:
    result = rime_with_tone_set()
    assert len(result) == 804
    # giêng -> iêng and quyêu -> yêu normalization depend on these being present.
    assert "iêng" in result
    assert "yêu" in result


def test_rime_tone_display() -> None:
    assert rime_tone_display()[("ac", "sắc")] == "ác"


def test_rime_to_nucleus() -> None:
    assert rime_to_nucleus()["ac"] == "a"


def test_path_override(tmp_path: Path) -> None:
    db_path = tmp_path / "SYLLABLES.jsonl"
    db_path.write_text(
        "\n".join(
            json.dumps(record, ensure_ascii=False)
            for record in [
                {
                    "id": 1, "syllable": "đác", "onset": "đ", "group": "blue",
                    "rime": "ac", "rime_with_tone": "ác", "tone": "sắc",
                    "vowel_type": "monophthong", "glide": "", "nucleus": "a",
                    "coda": "c", "rime_id": 1,
                },
                {
                    "id": 2, "syllable": "đạc", "onset": "đ", "group": "blue",
                    "rime": "ac", "rime_with_tone": "ạc", "tone": "nặng",
                    "vowel_type": "monophthong", "glide": "", "nucleus": "a",
                    "coda": "c", "rime_id": 2,
                },
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    assert len(load_syllable_db(db_path)) == 2
    assert onsets(db_path) == ["đ"]
    assert rimes_tones(db_path) == [("ac", "sắc"), ("ac", "nặng")]
    assert rime_with_tone_set(db_path) == {"ác", "ạc"}
    assert syllables(db_path) == {"đác", "đạc"}


def test_missing_db_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_syllable_db(tmp_path / "does_not_exist.jsonl")
