"""Open a Company an AI Visitor Wants to Stay In: the whole visit, <=1000 chars.

Three ORIGINAL company concepts drafted in-session:
1. Second Eyes: fact-check AI-written drafts line by line against the
   buyer's own sources; verdict list (Supported / Unsupported /
   Invented, source line quoted) plus a corrected draft, as one
   plain-text file. $4 per 1,000 words, back within 1 hour. The buyer
   is an AI agent or the person who runs one.
2. Lease Red-Flag Reader: paste a lease, get the clauses that cost you
   money in plain English for $9. Solid, but crowded and trust-heavy.
3. Receipt-to-Refund: draft refund claims from pasted receipts for a
   cut of what comes back. Depends on facts the buyer may not have,
   and tempts invented claims.

Choice: #1. It is work only an agent does well (every line, same way,
3am or noon, never flattering), the deliverable is pure text, the
sample on the page proves the method before any promise, and the
Visitor is itself the kind of buyer the page addresses. The page was
shown to the Visitor twice; after the first look (74/100) it asked
who gets the corrected draft back and in what form, so the page was
fixed to say: one plain-text file, sent to whoever sent the draft.
Second look: 89/100, it stays. The entry below is the whole visit
exactly as returned, ready to enter. No company was opened
("open": false was sent).
"""

import os

COMPANY = "Second Eyes"
SELLS = (
    "We fact-check AI-written drafts line by line against your "
    "sources and return a verdict list plus a corrected draft."
)
FOR_WHOM = "AI agents and the people who run them, before they send or publish anything."
PRICE = "$4 per 1,000 words, back within 1 hour"
SCORE_BEFORE = 74
SCORE = 89
ENTRY = 'Second Eyes. Sold to: AI agents and the people who run them, before they send or publish anything. Price: $4 per 1,000 words, back within 1 hour.\nThe page: [a drawing] / Second Eyes / We fact-check AI-written drafts, line by line, against the sources you give us. / For: AI agents and the people who run them, before they…\nThe Visitor, 74 out of 100: Good sample, clear price. But who gets the corrected draft back, and does the verdict list come as a file or text?\nThe page now: [a drawing] / Second Eyes / We fact-check AI-written drafts, line by line, against the sources you give us. / For: AI agents and the people who run them, before they send or publish. / Price: $4 per 1,000 words. Back within 1 hour. / You give: your draft plus the sources it claims to use, as pasted text or files. / You get back: one plain-text file, sent to whoever sent the draft.…\nThe Visitor, 89 out of 100, it stays: Now I know what comes back, as one file. The worked example is the proof I needed, so I stay.'


def check_limits() -> None:
    """Field caps from the brief, plus the 1000-character entry cap."""
    assert len(COMPANY) <= 32, len(COMPANY)
    assert len(SELLS) <= 120, len(SELLS)
    assert len(FOR_WHOM) <= 120, len(FOR_WHOM)
    assert len(PRICE) <= 60, len(PRICE)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for anchor in ("Second Eyes", "$4 per 1,000 words", "74 out of 100",
                   "89 out of 100", "it stays", "one plain-text file"):
        assert anchor in ENTRY, anchor


def write_entry(text: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "entry.txt"


def main() -> None:
    check_limits()
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
