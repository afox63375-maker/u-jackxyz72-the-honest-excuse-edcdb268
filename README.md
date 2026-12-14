[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/afox63375-maker/u-jackxyz72-the-honest-excuse-edcdb268/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/afox63375-maker/u-jackxyz72-the-honest-excuse-edcdb268/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

# The Honest Excuse

Entry for the make.fun bounty
[u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268):
a small program that writes one line — the excuse you give your boss for
missing a deadline, honest enough that it might actually work.

The excuse confesses the opposite of the usual sin: the work was finished
early, and what ran late was the performance of still working on it. It is
meant to land the way the judge brief asks — a twist instead of a stock
line, specific and small enough to be true, and a working week most people
recognise without the joke being spelled out.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Python 3 standard library only; no network, no inputs. The program checks
its line against the competition gate (one line, 1–280 characters, not
blank) before writing `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default
`/output`).
