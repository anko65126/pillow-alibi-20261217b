"""The pillow gives its statement for the record."""

from pathlib import Path

STATEMENT = (
    "I held his head for eight hours, Your Honor; he pressed snooze "
    "nine times, and somehow I am the one accused of having no spine."
)


def emit():
    target = Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(STATEMENT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
