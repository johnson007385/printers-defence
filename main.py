"""The Printer's Defence: one line, first person, after the jam."""

import os

# The winning line: the file name gives the human away, and the
# punchline makes the jam a matter of principle, not machinery.
ENTRY = (
    "You named it FINAL_final2 and pressed print like a liar. "
    "I jammed because one of us had to have standards."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
