"""Write the one-line entry for the 47 Tabs, One Typo bounty."""

import os
from pathlib import Path

ENTRY_PARTS = (
    "One correction, ",
    "46 more tabs: ",
    "my clipboard had ",
    "pasted the typo ",
    "everywhere, including ",
    "the CEO's ",
    "resignation template.",
)


def build_entry() -> str:
    return "".join(ENTRY_PARTS)


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str) -> Path:
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "entry.txt"
    path.write_text(entry, encoding="utf-8")
    return path


def main() -> None:
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()

