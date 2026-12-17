"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes one funny line in the umbrella's own voice. The gate allows
1 to 280 characters; the brief wants one English line, no lists or links.
"""

import os
from pathlib import Path

# Revised draft: a grievance only an umbrella holds — remembered solely
# when it rains, then folded away like something shameful.
EXCUSE = (
    "I didn't vanish; I retired mid-storm because you only remember me "
    "when it's raining and fold me like a guilty secret afterward."
)

MAX_CHARS = 280


def check_excuse(text: str) -> None:
    """Fail loudly if the line breaks the gate or stops being one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters")
    if "\n" in text:
        raise ValueError("excuse must be exactly one line")
    if "http" in text:
        raise ValueError("excuse must not contain links")


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    check_excuse(EXCUSE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    # Round-trip guard: the judge must read exactly this one line.
    if entry_path.read_text(encoding="utf-8").strip() != EXCUSE:
        raise RuntimeError("entry.txt does not match the intended excuse")


if __name__ == "__main__":
    main()
