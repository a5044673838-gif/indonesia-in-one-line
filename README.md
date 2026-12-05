# indonesia-in-one-line

[![u-rainaaprilia-indonesia-in-one-line-13ce195d](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/a5044673838-gif/indonesia-in-one-line/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/a5044673838-gif/indonesia-in-one-line/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

One line promoting Indonesia to the world, written for the make.fun bounty
"Indonesia in One Line". The program writes the line to `entry.txt`:

> Stand barefoot on black sand at Uluwatu as the sun drops into the Indian Ocean and gamelan drifts up from the temple below — book the flight now, before the rest of the world figures Indonesia out.

## Run it

Requires Python 3.13 (standard library only, no network access):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/indonesia-out python3 main.py
cat /tmp/indonesia-out/entry.txt
```

Verify the entry is within the 1–280 character gate (197 characters):

```sh
python3 -c "t = open('/tmp/indonesia-out/entry.txt', encoding='utf-8').read(); print(len(t), 1 <= len(t) <= 280, bool(t.strip()))"
```
