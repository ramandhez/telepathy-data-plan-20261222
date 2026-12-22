"""Make.fun entry for forgot-reply: Generates a witty excuse for forgetting to reply to a text."""

from pathlib import Path

LINE = "I saw your text, mentally drafted a masterpiece reply, and assumed telepathy was covered under my data plan."


def get_output_path() -> Path:
    """Returns the destination path for the entry text file."""
    return Path("/output/entry.txt")


def main() -> None:
    # Twist: The joke shifts blame from ordinary procrastination to an absurd expectation of wireless telepathic transmission.
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
