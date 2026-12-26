"""The excuse note an alarm clock writes for its owner."""
from pathlib import Path

LINE = (
    "Dear boss: I rang three times, he negotiated like it was a "
    "hostage situation, and the snooze button - my sworn enemy - won again."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
