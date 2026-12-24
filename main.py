"""One Sentence: The Text Message You Wish You Had Sent.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class UnsentText:
    """The message, assembled the way it would have been typed."""

    LIMIT = 240

    def __init__(self):
        self.greeting = "hey."
        self.body = (
            "I know it's been three years but I still think about "
            "that night on your porch and I should have just said stay"
        )

    def render(self):
        line = f"{self.greeting} {self.body}"
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(UnsentText().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
