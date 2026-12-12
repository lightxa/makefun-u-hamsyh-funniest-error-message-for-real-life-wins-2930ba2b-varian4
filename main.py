"""Write one deadpan real-life error message to the entry file."""

from pathlib import Path

ENTRY = (
    "Error 404 NOT FOUND: your glasses cannot be located because "
    "they are currently supervising the search from your forehead."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"words={len(ENTRY.split())} chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
