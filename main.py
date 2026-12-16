#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: one calm line (gate: 1-140 chars).

The judge brief, in order: name the outage / status page / 3 a.m. hour;
keep a 3 a.m. reader steady; earn a real laugh particular to a 3 a.m.
outage; land in one breath; stay honest and useful about what is known
or being done, without pretending the fix is already in.

Angle chosen -- the reader's own behaviour, not the team's heroics.
The obvious field entries say some version of "we're on it, go back to
sleep" or make a coffee joke; both centre the team and tell the reader
nothing. The specific, repeatable pain of a 3 a.m. status page is the
reader hammering refresh, as if refreshing were a contribution. So the
joke gives the refresh button the night off: it is particular to a
status page (no other 3 a.m. text has a refresh button to relieve),
it gently stops the one useless thing the reader is doing, and it
does the calming by permission rather than by reassurance theatre.

Honesty audit -- every claim in the line is a claim a real status page
could truthfully post mid-incident, and none of them over-promises:
  * "we're down" names the outage plainly; no "degraded performance"
    euphemism, which is what actually alarms people at 3 a.m.
  * "the bad deploy is being rolled back" says what is being done and
    implies a known cause, without claiming the fix has landed --
    the rollback is in progress, not complete.
  * "next update in 15 minutes" is the useful part: a bounded wait
    with a named time is what lets a reader stop refreshing, which
    is exactly what the joke just told them to do. Joke and utility
    point the same way instead of competing for the 140 characters.
  * The only number besides the hour is 15, and it is a commitment
    the page controls, not a prediction about the fix -- so the line
    cannot be falsified by the incident running long.
"""

import os
import sys

ENTRY = (
    "3 a.m. status: we're down, the bad deploy is being rolled back, "
    "and your refresh button is officially off duty — next update "
    "in 15 minutes."
)

MIN_CHARS = 1
MAX_CHARS = 140


def audit() -> None:
    """Re-check the brief's five criteria against the line itself.

    The line must name the hour and the outage, say what is being
    done without claiming it is done, give the reader a bounded
    wait, and keep the joke on the refresh button -- the one object
    only a status-page reader is holding at 3 a.m. If a future edit
    drops any of those, it fails here instead of in front of the
    judge. It must also stay one sentence in substance: the only
    full stops allowed are the two in "a.m." and the final one.
    """
    required = (
        "3 a.m.",            # names the hour (criterion 1)
        "we're down",        # names the outage, no euphemism (1, 5)
        "being rolled back", # action in progress, not finished (5)
        "refresh button",    # the particular joke (3)
        "off duty",          # permission to stop, the calming (2)
        "next update in 15 minutes",  # bounded wait (2, 5)
    )
    for claim in required:
        if claim not in ENTRY:
            raise ValueError(f"entry text is missing {claim!r}")
    if ENTRY.count(".") != 3:
        raise ValueError("entry must be one sentence plus 'a.m.'")
    if "fixed" in ENTRY or "resolved" in ENTRY:
        raise ValueError("entry must not pretend the fix is in")
    if not ENTRY.endswith("15 minutes."):
        raise ValueError("the bounded wait must close the line")


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main(argv: list[str]) -> int:
    audit()
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
