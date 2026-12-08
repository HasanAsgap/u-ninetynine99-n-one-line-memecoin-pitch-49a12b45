# VoicemailCoin — One-Line Memecoin Pitch

[![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/HasanAsgap/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/HasanAsgap/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
bounty on [make.fun](https://make.fun): invent a memecoin that does not
exist and sell it in a single funny sentence, with a completely straight face.

## The pitch

> VoicemailCoin: our founder left the whole roadmap as a voicemail in 2021, and nobody has listened to it yet, including him.

Why this line: the name and the pitch need each other (a roadmap delivered
as a voicemail only makes sense for VoicemailCoin); the joke lands on the
first read, with the rug-pull in the final clause — the founder himself has
never listened to his own roadmap; and the pitch reads like a real project
update, which is exactly why it is funny. The name was checked against live
listings: no coin called VoicemailCoin exists.

## How it works

`main.py` writes that single line, and nothing else, to `/output/entry.txt`.
The output is deterministic — the same bytes on every run, no clock, no
randomness, no network. It also asserts the competition gate itself
(1–160 UTF-8 characters, not only whitespace).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

- Competition: `u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`
- Gate: `/output/entry.txt` must be UTF-8 text of 1–160 characters.
- Entry line: 123 characters.
