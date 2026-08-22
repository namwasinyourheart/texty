from __future__ import annotations

from pathlib import Path

try:  # Pydantic v2
    from pydantic_settings import BaseSettings
except ImportError:  # Fallback for Pydantic v1
    from pydantic import BaseSettings


class Settings(BaseSettings):
    """Application-wide configuration for the texty package."""

    vietnamese_syllable_vocab_path: Path | None = Path(__file__).resolve().parent / "data" / "SYLLABLES_20260721.txt"

    vietnamese_syllable_db_path: Path | None = Path(__file__).resolve().parent / "data" / "SYLLABLES.jsonl"

    class Config:
        env_prefix = "TEXTY_"
        case_sensitive = False


settings = Settings()
