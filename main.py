"""One-star review of Planet Earth.

Writes a single-line review to the output path, resolved in order from
ENTRY_OUTPUT, then OUTPUT_DIR or MAKEFUN_OUTPUT_DIR plus "/entry.txt",
then the default "/output/entry.txt".

Standard library only. The text is validated before it is written:
it must be 1 to 159 characters and not only whitespace.
"""

import os

ENTRY = "One star: advertised 'blue planet', but the blue part is 71% undrinkable and the rest is on fire."

MIN_LENGTH = 1
MAX_LENGTH = 159


def resolve_output_path():
    """Return the output path, honouring the documented env overrides."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    directory = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    if directory:
        return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
