"""Write the one-sentence AgentQuest entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Let each daily check-in reveal one tile of a weekly quest map, and "
    "completing the map mints a badge whose rarity rises with every friend "
    "you bring to finish theirs."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
