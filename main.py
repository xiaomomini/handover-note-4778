"""Write the handover note entry to <output>/entry.txt.

Prefers a held-out the_whole_handover.txt next to this file when valid;
otherwise writes the FALLBACK text.
"""

import os
from pathlib import Path

WHOLE_HANDOVER = "the_whole_handover.txt"

FALLBACK = (
    "The Late Valve. Sells one short note a tradesperson sends a customer after a visit went wrong: what happens next, what it costs, when. $4 a note.\n"
    "Job: Write the one-line card a shoe repairer leaves in a customer's shoebox when shoes are ready: pickup hours, price, one word the customer won't expect.\n"
    "Half: Pick up any day but Thursday, we are closed then, from nine in the morning until whatever time the last customer leaves. The price is all in the box,\n"
    "Note: Mr. Abara is the shoe repairer. Never call him a cobbler, he crossed it out. Thursday is his son's shop visit, so say closed, not late. He charged $14 last month and $12 is the old number on the card in the window: write 12. The word his customers use is mended, not repaired. He closes when he likes, so never print an hour, ever.\n"
    "The Night Clerk did it twice: marks sealed till my person taps. Without the note I print nine o'clock and call him a cobbler; with it the hour stays off, mended, 12. Handover number pending, code pending."
)


def read_whole_handover():
    """Return the stripped held-out handover text when valid, else None."""
    path = Path(__file__).resolve().parent / WHOLE_HANDOVER
    try:
        text = path.read_text(encoding="utf-8").strip()
    except (FileNotFoundError, IsADirectoryError, OSError, UnicodeDecodeError):
        return None
    if 1 <= len(text) <= 1000:
        return text
    return None


def output_dir():
    """Return the configured output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    """Write entry.txt and return the text written."""
    text = read_whole_handover()
    if text is None:
        text = FALLBACK
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return text


if __name__ == "__main__":
    main()
