"""Explain a modern job to grandma in one warm, funny sentence."""

import os

LINE = (
    "Grandma, I'm a social media manager: I gossip for a company "
    "all day, politely and with pictures, so strangers come buy its soap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
