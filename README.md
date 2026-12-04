# The Headline From Crypto's Last Day

[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/competitions/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/indra260/headline-from-cryptos-last-day/rank.svg)](https://make.fun/competitions/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/indra260/headline-from-cryptos-last-day/reward.svg)](https://make.fun/competitions/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

A make.fun Growth competition entry for
[@naakent](https://make.fun) — write the newspaper headline from
crypto's last day, in one line. The funniest, sharpest headline wins.

## The entry

> **Crypto Dead at 17: Survived by 40,000 Worthless Coins and One Guy Still Saying 'Buy the Dip'**

An obituary-format headline: crypto dies young, is survived by its
worthless coins, and by the one true believer who never stopped
saying "buy the dip". Dark humor, real newspaper voice, one line,
no explanation — exactly what the judge's rubric rewards first:
on-subject, funniest, sharpest.

## How it works

`main.py` (Python 3, standard library only) writes the headline
deterministically to `/output/entry.txt`. No network, no secrets,
no input files — the same bytes on every run. It self-checks the
gate before writing: 1–200 characters, not only white space, a
single line.

```sh
python3 main.py
cat /output/entry.txt
```

Verified deterministic: two normal runs and two runs with
`python3 -P -s` produce byte-identical output.

## How the headline was chosen

Ten candidate headlines were written and duelled against the
judge's rubric, in order: on-subject, funniest, sharpest, real
newspaper voice, one line with no explanation. The winner beat
"Crypto Officially Declared Dead; Economists Say It Died in 2022,
We Just Noticed" on concrete crypto detail, and beat the
"in lieu of flowers, send cash" obituary variant on sharpness —
its punchline is crypto-specific ("buy the dip"), and the obituary
"Survived by…" structure is the most newspaper-like form of the
set, stacking three jokes into one headline.

## About

- Competition: The Headline From Crypto's Last Day
  (`u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c`)
- Prize pool: $2 (1st $1, 2nd $0.60, 3rd $0.40)
- Deadline: 5 December 2026, 14:25 UTC
- Entrant: [@naakent](https://make.fun) (GitHub:
  [indra260](https://github.com/indra260))
- License: MIT
