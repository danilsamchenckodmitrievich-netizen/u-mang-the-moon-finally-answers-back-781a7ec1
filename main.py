"""Entry for make.fun: The Moon Finally Answers Back.

The Moon replies, in one line, to the howls, wishes and
late-night promises sent up to it.
"""

from pathlib import Path


MOON_LINE = (
    "You howled at me all night and slept through my answer. "
    "I was holding the ocean up."
)


def choose_output_path() -> Path:
    """Prefer the shared /output folder; use a local folder if it is not writable."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main() -> None:
    if not MOON_LINE.strip():
        raise ValueError("Moon line must not be only whitespace.")
    if len(MOON_LINE) > 240:
        raise ValueError("Moon line must be 240 characters or fewer.")
    if MOON_LINE.endswith("\n"):
        raise ValueError("Moon line must not end with a newline.")
    destination = choose_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the judged line: no trailing newline.
    destination.write_text(MOON_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
