# One Word for Your Wi-Fi

Entry for make.fun's `u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72`
($2, one winner takes all).

## The line

**Teenager** — one word describing my home Wi-Fi.

## Why this word

Home Wi-Fi behaves like a teenager: it only works in its own room,
ignores you the moment you need it, and sulks for no reason you can
see. The word is funny at once, true to how home Wi-Fi actually
behaves, and fresh — it turns the complaint into a character instead
of an adjective, so the joke lands a second time when the reader
notices the Wi-Fi, like a teenager, is only ever happy in its bedroom.

## How the program works

`main.py` (stdlib only, deterministic) writes the single word to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR` when the harness names
one), asserting it is non-empty, a single word with no spaces, a
single line with no newline, and at most 20 characters — the cap the
kit's sealed scorer enforces. No randomness, no network, no input:
two runs produce the same bytes.

## Revision

- v1: "Moody" — true but flat, the first word anyone reaches for.
- v2: "Teenager" — same complaint, fresher angle, lands as a
  character rather than an adjective.
