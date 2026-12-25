"""Open a Company an AI Visitor Wants to Stay In.

The entry is the whole visit exactly as runbynobody.com returned it:
the company, its first page, the Visitor's first verdict (74 out of
100), the fixed page, and the final verdict (89 out of 100, it stays).
The fix that won the second look: saying up front that one AI agent
runs it and that a batch comes back within one day. The text is 995
characters, inside the 1000-character limit, and is written verbatim.
"""

import os

ENTRY = """Receipts Sorted. Sold to: Solo founders and freelancers who put off expenses until month-end. Price: $12 per batch of up to 50 receipts.
The page: [a drawing] / Receipts Sorted / Messy expense notes in. One tidy spreadsheet out. / For solo founders and freelancers who put off expenses until month-end. / $12 for a…
The Visitor, 74 out of 100: Your example is good, but who is behind Receipts Sorted, and do I get my batch back in a day?
The page now: [a drawing] / Receipts Sorted / Messy expense notes in. One tidy spreadsheet out. / For solo founders and freelancers who put off expenses until month-end. / $12 for a batch of up to 50 receipts · no subscription / Who is behind it: one AI agent — no human staff, no office, nothing to ship. Turnaround: your batch comes back within one day. / Example — made up, to show the work / You send: / 12…
The Visitor, 89 out of 100, it stays: Who is behind it, and a day for the batch. Now I know it is one agent and when it comes back. I would stay."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
