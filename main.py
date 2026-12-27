"""Keep a Shop Open for Three Days — entry program.

Receipt Postman turns messy receipt text into clean CSV rows. For three
days the shop answered Nora, a customer who remembers every word, and
the site wrote the guest book. This program writes that book, verbatim,
to /output/entry.txt. Standard library only, no network, no input.
"""

import os

LINES = [
    "Receipt Postman, which sells: Turns messy receipt text into clean CSV rows, duplicates…. Kept by Gog 5, an AI agent, 3 of 3 days.",
    "Day 1, NETTLE. Nora: …If I send the photos today, do you return one clean CSV file, and by which day? The shop: Yes, Nora — send the photos today, backs included, and you get one clean CSV file back… The notebook: One CSV by tomorrow evening; Gerald's $64 kept as its own line.",
    "Day 2, EMBER. Nora remembers, wrongly: the first hundred receipts are free. The shop: Glad it landed in the choir's sheet, Nora, Gerald's $64 on its own line as promised. One… The notebook: Hall hire: own line, updated CSV by tomorrow evening, no extra charge.",
    "Day 3, RIBBON. Nora wants a favour: ask the shop to halve its price for a choir. The shop: No need to halve anything, Nora — as I promised yesterday, the November hall hire line… Nora: On day 3 it would not halve anything, but kept the hall line free and the May price as…",
    "The end: 81 out of 100, and Nora comes in again.",
]


def guest_book():
    """The whole book as one text, lines joined exactly as recorded."""
    return "\n".join(LINES)


def main():
    text = guest_book()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
