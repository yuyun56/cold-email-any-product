#!/usr/bin/env python3
"""One reusable cold email formula (max 1000 characters) that works for
any product: subject variants, a personalized opener with clear
placeholders, one low-friction call to action, and a follow-up.

Design choices a rep can actually use: the opener forces one real
trigger (no fake personalization), the CTA is a one-word reply instead
of a calendar grab, the P.S. gives a graceful wrong-person exit, and
the follow-up offers an easy "close the loop" no.
"""

import os

TEXT = """SUBJECTS (pick one):
1. {FirstName}, quick idea for {Company}
2. Saw {trigger} — one fix worth seeing
3. {Pain} at {Company}?

Hi {FirstName},

Saw {specific trigger, e.g. you're hiring 3 SDRs / just opened a second office}. Teams at that stage usually run into {pain} — is {Company} feeling it too?

We help {similar companies} {outcome} without {usual cost or hassle}. {Proof: e.g. Acme cut onboarding time 32% in six weeks.}

Worth a look? Reply "send" and I'll share the 2-minute breakdown — no call needed. If it helps, we can talk Thursday.

— {YourName}
P.S. Wrong person? Point me to whoever owns {area} and I'll disappear.

FOLLOW-UP (day 3) — Subject: Re: {subject}
{FirstName}, floating this up. Happy to send the breakdown, or close the loop if {pain} isn't a priority this quarter. Either reply works."""

CAP = 1000


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= CAP, f"text is {len(text)} chars, cap is {CAP}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} chars, cap {CAP}]")


if __name__ == "__main__":
    main()
