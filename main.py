"""Write the group-chat-ending reply entry."""
import os
from pathlib import Path

ENTRY = (
    "New rule: whoever types next has to voice-note it in a movie-trailer "
    "voice. Choose wisely."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
