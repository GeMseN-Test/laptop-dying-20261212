"""Write the dying laptop's last line to the entry file."""

import os

LINE = (
    "1%, flickering, fan screaming: coffee, a toddler and your "
    "screwdriver couldn't kill me. A blanket did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
