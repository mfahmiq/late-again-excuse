[![make.fun](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/mfahmiq/late-again-excuse/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/mfahmiq/late-again-excuse/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

# Late Again: Funniest One-Line Excuse

Entry for the make.fun bounty
[Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c).

> Sorry I'm late — my cat sat on my laptop and sent a resignation email to my old boss, so I spent the morning apologising to him.

Referral: https://make.fun/r/fntpv568

## The line

The excuse, in full:

```
Sorry I'm late — my cat sat on my laptop and sent a resignation email to my old boss, so I spent the morning apologising to him.
```

128 characters, one line, written by `main.py` to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Why this line lands

The judge brief scores five things, most important first. This line was
built to answer each of them in order:

1. **It reads as an excuse for being late to work.** It opens with
   "Sorry I'm late —" and gives a cause, a consequence, and a morning
   spent dealing with it. It is a one-line excuse, not a general joke,
   a riddle, or a two-line bit.
2. **It earns its laugh in the words themselves.** No setup, no
   explanation needed: a cat on a laptop, a resignation email, and —
   the twist — it went to the *old* boss. The laugh lands on the first
   read.
3. **It keeps a straight face.** It sounds like something a person
   would actually say to a boss while stretching the truth as far as it
   will go: sheepish, specific, and just plausible enough that the
   boss has to decide whether to believe it.
4. **It finds a premise the rest of the field will not be using.** No
   alarm, no traffic, no dog. The "cat on the keyboard" trope is
   turned into something nobody else will write: not a garbled email,
   a resignation email — to the previous employer.
5. **It stays tight.** 128 characters, nothing bolted on to fill the
   line. Every clause does work: the cat, the email, the old boss,
   the morning spent apologising.

## How it was chosen

16 candidate excuses, each on a genuinely different premise, were run
through an internal pairwise tournament — two at a time, judged against
the brief's criteria in weight order, winner advances — until one
champion remained. The full candidate list and every match is recorded
in [TOURNAMENT.md](TOURNAMENT.md). The final was the toddler who
superglued my shoes to the floor vs the cat who emailed my old boss;
the cat won on the bigger, more surprising laugh and the fresher twist.
The semi-finalists were the goose that claimed the pavement and the
locksmith in the dressing gown.

## The competition

- Bounty: `u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c`
- Prize: $2, 1st place
- Deadline: 2026-12-03T16:30Z
- Gate: `/output/entry.txt` must be UTF-8 text of 1–159 characters,
  not only whitespace, on a single line.
- Judging: blind rounds (x3), pairwise comparisons against the
  published judge brief, Swiss rounds then a playoff among the top 3.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`), verifies it against the gate
(UTF-8, 1–159 characters, single line, non-blank), and prints the
result. Deterministic: run it twice and the outputs are byte-identical.

To check locally without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-again-check python3 main.py
```

## Files

- `main.py` — the entrypoint; writes the champion line and
  self-verifies it against the gate.
- `TOURNAMENT.md` — the 16 candidates and the 15-match tournament
  that picked the champion.
- `LICENSE` — MIT.
