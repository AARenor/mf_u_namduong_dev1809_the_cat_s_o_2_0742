"""Write one short resignation line for a make.fun bounty."""

import os
import sys

TEXT = "I resign. You call it the 4 a.m. zoomies. I call it a performance review."


def resolve_output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = resolve_output_dir()
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
