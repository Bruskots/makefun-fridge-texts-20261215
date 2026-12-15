"""The Fridge Texts at 3AM -- one line, sent by the fridge.

The whole entry is a single text message: dry, slightly needy, and
oddly observant about what happens in the kitchen after midnight.
Running this program writes that line to /output/entry.txt, which is
the file the make.fun gate reads (UTF-8, 1 to 160 characters).
"""

import os

# The message itself. Lowercase, like a text sent half-asleep; the
# fridge has clearly seen this exact scene before ("again"), and its
# loyalty is the punchline it refuses to make a fuss about.
LINE = (
    "3am. you're eating shredded cheese straight from the bag, "
    "standing in my light like a raccoon again. I won't tell. I never do."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line):
    """Fail loudly rather than hand the gate an invalid entry.

    The sealed scorer wants UTF-8 text of 1 to 160 characters that is
    not only white space; this entry is also meant to stay one line,
    because a fridge texting at 3am does not send paragraphs.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if it cannot be encoded as UTF-8
    return line


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the one-line entry to ``path`` and return the line."""
    check_gate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return line


def main():
    line = write_entry()
    print(line)


if __name__ == "__main__":
    main()
