"""Deterministic generator for an everyday human error message."""

import os
from pathlib import Path

ERROR_MESSAGE = (
    "HTTP 405 Method Not Allowed: You pushed a clearly labeled Pull door twice, "
    "then rattled the handle so bystanders assume it's locked."
)


def build_entry() -> str:
    """Return and validate the single-sentence error message."""
    text = ERROR_MESSAGE.strip()
    if not (1 <= len(text) <= 180) or "\n" in text or "\r" in text:
        raise ValueError(f"Entry violates length or single-line gate: {len(text)}")
    if text.count(".") != 1 or not text.endswith(".") or "?" in text or "!" in text:
        raise ValueError("Entry must be a single sentence ending in one period.")
    if len(text.split()) > 25:
        raise ValueError(f"Entry exceeds 25 words: {len(text.split())}")
    return text


def main() -> None:
    """Write the deterministic error message to MAKEFUN_OUTPUT_DIR/entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
