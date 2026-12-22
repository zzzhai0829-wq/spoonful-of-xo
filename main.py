"""Write the one-sentence entry for the instant-noodle upgrade bounty."""

import os

ENTRY = (
    "Fold a spoonful of XO sauce through steaming noodles, letting "
    "dried scallop, shrimp and chili oil melt into a glossy, briny, "
    "smoky coating worthy of a Cantonese restaurant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
