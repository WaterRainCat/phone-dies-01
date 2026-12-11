# IDEA.md — Phone Dies at 1%: One-Line Joke

## The moment

The phone hits 1% and dies. Everyone has lived it: the last bar, the
bargaining with the charger, the goodbye text typed one letter per second.
The joke has to be about *that* moment — not batteries in general, not
phones in general.

## The line

> My phone died at 1% right after I sent 'on my way,' so now I'm late, unreachable, and technically a liar.

## Why this line

- **Specific, not generic.** It names a concrete action — sending "on my
  way" — instead of gesturing at "my phone died lol". The reader can see
  the exact second it happened.
- **The turn is the punchline.** The phone dying doesn't just strand the
  speaker; it retroactively turns an honest message into a lie. The laugh
  comes from a direction the first half doesn't telegraph.
- **Warm and self-recognising.** The speaker is the butt of the joke, not
  anyone else. The reader laughs *with* the moment, remembering the time
  it happened to them.
- **Tight.** One sentence, no setup padding, no filler words. It lands in
  one breath, out loud, the first time you read it.
- **No clichés.** No "my phone has commitment issues", no "RIP battery",
  no charger-as-ex-lover gag. The humour comes from the situation itself,
  not from a template.

## Alternatives considered and rejected

- *"At 1%, my phone typed 'I love y—' and died"* — the cut-off text gag is
  the first idea everyone has; the judge will have seen it a dozen times.
- *"My phone died at 1% mid-sentence, leaving my mum with 'Don't worry,
  I'm—'"* — warm, but the panic-of-others angle is slower and the turn is
  weaker than the liar twist.
- *"Per my last ema—"* — funny, but it leans on office-email in-jokes
  rather than the universal 1% panic, so it loses on instant recognition.

## Implementation

`main.py` writes the line verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), no trailing newline, and asserts the gate itself
(1–140 characters, single line) before writing. Python 3.13 standard
library only, deterministic: the same bytes every run.
