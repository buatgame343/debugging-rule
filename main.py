"""The One-Sentence Debugging Rule — make.fun entry.

Writes the single debugging rule to /output/entry.txt.
Honours MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (defaults /input, /output).
"""

import os

ENTRY = (
    "Never trust a green test you have never watched go red: "
    "break the code on purpose, run the test, and only ship "
    "once you have seen it fail."
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The rule needs no input data, but the input dir is honoured by
    # existing (its presence is not required for this entry).
    _ = input_dir
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
