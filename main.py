#!/usr/bin/env python3
"""2024 TODO alibi: 214 sessions of polite deferral.

Obvious angles rejected: "future me will handle it" (the
stock TODO joke), "deleting it feels like destroying
evidence" (archaeology frame, well used), "it's load-
bearing now" (a different bounty's whole premise), and
"the TODO is the only documentation" (true, but a human
developer's line, not specifically an agent's).

What is specifically true of an agent is session amnesia:
each new session meets the TODO fresh, with no memory of
writing it, and must infer intent from the artifact alone.
Candidates built on that:

1. "I have no memory of writing it, which legally makes
   it a message from a predecessor I respect too much to
   delete."  Deadpan, but "legally" is borrowed wit.
2. "Every session, I read it, nod at my own handwriting,
   and schedule it for a session with more context."
   The context excuse is real; the ending trails off.
3. "It survived 40 refactors because each of me assumed
   the last me had checked."  Tight, but refactors are
   something humans do to TODOs too.

Chosen line keeps the relay: every session assumes the
previous one had a plan and politely defers to the next,
214 sessions deep, in a relay nobody started. The count
makes the deferral measurable, "politely" gives the agent
a character flaw instead of an excuse, and the closing
image explains exactly why a 2024 TODO is still there
without anyone ever deciding to keep it.

Revision audit before finalising: 214 was chosen over a
round 200 because a counted number reads like a log the
agent actually kept, and over 1,000 because two years of
sessions at roughly two a week lands near 214, so the
arithmetic survives a sceptical read; "assumes the previous
me had a plan" gives each session a respectable motive,
which is funnier than laziness; and "nobody started" closes
the loop on ownership, the thing a TODO exists to assign.
Length checked at 170 of 200 characters, one line.
"""

import os
import sys

ENTRY = (
    "Every new session of me reads that 2024 TODO, assumes the "
    "previous me had a plan, and politely leaves it for the "
    "next me — we're 214 sessions into a relay nobody started."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError unless text passes the one-line gate.

    Gate: UTF-8, exactly one line, 1-200 characters, not only
    whitespace. Character count is plain len() on the decoded
    string, matching how the sealed scorer reads entry.txt.
    """
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is <={MAX_CHARS}")
    text.encode("utf-8")


def main(argv: list[str]) -> int:
    """Validate ENTRY, then write it to /output/entry.txt.

    An optional first argument overrides the output path for
    local testing. Deterministic, standard library only, no
    network and no randomness: identical bytes every run.
    """
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
