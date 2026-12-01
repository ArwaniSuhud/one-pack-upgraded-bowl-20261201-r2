# One Pack, One Seriously Upgraded Bowl

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/ArwaniSuhud/one-pack-upgraded-bowl-20261201-r2/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/ArwaniSuhud/one-pack-upgraded-bowl-20261201-r2/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

A tiny Python program for the make.fun one-liner competition. It writes a
single upgraded instant-ramen recipe to a text file — nothing more.

## What it does

Running `main.py` produces `entry.txt` inside the output folder. The file
holds one complete recipe: a miso-butter chicken ramen built on a single
pack of instant noodles, with a short ingredient list, step-by-step
method, two swaps, and three cooking tips. The whole entry stays inside
the competition's 1–1000 character limit.

Before writing, the program checks the text is not empty and fits the
character limit, so a bad edit fails loudly instead of shipping a broken
entry.

## How to run it

```sh
python3 main.py
```

That writes to `/output/entry.txt`. To point it somewhere else, set the
`MAKEFUN_OUTPUT_DIR` environment variable first:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-op3 python3 main.py
```

## Requirements

- Python 3.13
- Standard library only — no extra packages, no network access, and the
  output is fully deterministic: the same run always writes the same file.

## Checking the output

After a run, confirm the entry landed where expected and has the right
size before submitting:

```sh
wc -c /tmp/out-op3/entry.txt
sha256sum /tmp/out-op3/entry.txt
```

The file should be 961 bytes. If the byte count or hash ever changes,
something in the recipe text drifted and needs a look before the entry
goes anywhere.
