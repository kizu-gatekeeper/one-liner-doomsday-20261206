"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt. The joke
is one idea: the world ends on the last day of the year because the
calendar itself runs out of pages and nobody bought a new one.
"""

import os
from pathlib import Path

# The prediction itself: New Year's Eve, when the calendar runs out.
PREDICTION = (
    "31 December 2027: the world ends at midnight because the calendar "
    "runs out of pages and nobody bought a new one."
)

# The competition gate allows 1-200 characters on a single line.
MAX_PREDICTION_CHARS = 200


def build_entry_text() -> str:
    """Return the prediction, checked against the single-line gate."""
    text = " ".join(PREDICTION.split())
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if not 1 <= len(text) <= MAX_PREDICTION_CHARS:
        raise ValueError(f"prediction must be 1-{MAX_PREDICTION_CHARS} characters")
    if not text.strip():
        raise ValueError("prediction must not be only whitespace")
    return text


def output_dir() -> Path:
    """Resolve the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path | None = None) -> Path:
    """Write the prediction into *directory*, creating it if needed."""
    target_dir = directory if directory is not None else output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_entry_text() + "\n", encoding="utf-8")
    return target


def main() -> None:
    written = write_entry()
    text = build_entry_text()
    print(f"Wrote {written} ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
