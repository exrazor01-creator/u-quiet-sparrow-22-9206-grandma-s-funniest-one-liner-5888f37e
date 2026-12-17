#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: one text, 120 characters at most.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 120
characters, not only white space. The judge compares grandma texts
on, in order: a funny one-line text a grandma would send; a joke
that lands through surprise, a sharp turn or a warm punchline; her
voice, her typing and her gentle mischief; clarity in a single
read; and freshness over a stock punchline or recycled cliche.
Length for its own sake does not count.

Reasoning behind the chosen line:
- It opens as a real grandma text, not a stand-up setup: the
  affectionate address "Sweetheart," promises something warm, and
  the very next clause spends that warmth on a confession -- she
  has told her bingo ladies the recipient died. The gap between
  the endearment and the lie is the first laugh, and it is hers:
  only a grandma can be this loving and this ruthless in one
  breath, which is the gentle-mischief criterion in action.
- The motive is pure grandma economics: "the sympathy pie is
  excellent". She did not lie for drama or money; she lied for
  baked goods, and she has clearly already tasted the evidence.
  "Excellent" is a food critic's verdict delivered mid-confession,
  so she sounds pleased with herself rather than sorry, and the
  pie gives the lie a concrete, cosy payoff a reader can picture.
- The punchline is an instruction, not a remark: "please stay
  dead till Sunday". "Please" keeps her manners impeccable while
  she asks for something outrageous, and "till Sunday" implies a
  whole schedule -- church, dinner, the ladies checking -- that
  the recipient must not ruin by being visibly alive. The joke
  ends on the deadline, so nothing sags after it.
- Every noun earns its place: bingo ladies (her social world and
  its gossip economy), sympathy pie (the motive), Sunday (her
  calendar). No clause explains another; the reader assembles the
  scene in one read, which is what the single-read criterion asks.
- At 112 characters it sits inside the 120 gate with the scene
  complete: endearment, confession, motive, instruction. Cutting
  "please" would save a word and lose her politeness; adding a
  sign-off would push the punchline off the end of the line.
- The em dash does the timing: "you'd died — the sympathy pie"
  cuts from the confession straight to its reward with no apology
  in between, so she sounds like she is reporting a successful
  errand. A full stop there was tested and made her sound solemn;
  the dash keeps her brisk, pleased and already planning Sunday.

Drafts considered and rejected:
- "Sweetheart, I changed my will to whoever visits first. Soup's
  on -- consider this text the starting gun." Sharp, and the soup
  is good grandma bait, but the will-as-race is a premise many
  entrants will reach; the bingo lie is a scene only she inhabits.
- "Sweetie, your ex liked my photo, so I invited her to Sunday
  dinner. Bring wine and better decisions." Modern and mischievous,
  yet it needs the reader to supply a whole dating history, and
  "better decisions" scolds where the chosen line conspires.
- "I added you to the church prayer list as 'urgent.' You're not
  sick, sweetheart. You're single." Clean final word, but the
  single-grandchild joke is the stock grandma punchline the brief
  warns against; freshness loses to it.
- "Darling, I told my bingo ladies you'd died for the sympathy
  pie. It's excellent, so stay dead till Sunday." Close, but
  stating the motive up front ("for the sympathy pie") spends the
  reveal early; the chosen order lets the pie arrive as a verdict
  after the confession, which times the turn better.
- Any caps-lock, autocorrect or "sent from my iPad" typing gag.
  Those jokes are about phones, not about her; the brief rewards
  her voice and mischief, and a typing error is the first costume
  every entrant puts on a grandma.
- Any cookies, knitting or "eat more, you're skinny" line. Warm,
  true, and exactly the sweet cliche this entry refuses: she is
  funnier when she is getting away with something.

Chosen text: 112 characters, 20 words, one line -- an endearment,
a confession, a pie worth lying for, and a polite request to stay
dead until Sunday.
"""

import os
from pathlib import Path

ENTRY = (
    "Sweetheart, I told the bingo ladies you'd died — the sympathy "
    "pie is excellent, so please stay dead till Sunday."
)

MAX_CHARS = 120
# The judge rewards one line that works in a single read; a word
# cap guards that directly, since 120 characters of short words
# could still ramble. The chosen line is 20 words, so 24 leaves
# headroom for a revision without letting a second joke creep in.
MAX_WORDS = 24


def validate(text: str) -> str:
    """Enforce the gate plus exactly one clean line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end on its punchline punctuation")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    if len(set(w.lower().strip(".!?—:,") for w in words)) < len(words) - 2:
        # A crisp text may repeat a word once or twice ("dead" is
        # the joke, said twice on purpose); heavier repetition
        # reads as padding, not rhythm.
        raise ValueError("entry repeats words too heavily for one crisp line")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
