# The Robots Moved In: One-Line Joke Contest

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![Rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/arymel46-cmyk/robots-moved-in/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![Reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/arymel46-cmyk/robots-moved-in/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

## The joke

> My robot vacuum picks up my socks, tidies my shoes, and logs every crumb it finds — it isn't cleaning, it's building a case against me.

One line, 135 characters. A deadpan take on the robot vacuum that already
tidies your home: it picks things up, it puts shoes away, it maps every crumb
— and the punchline re-reads all of that as evidence gathering. The twist
lands on the very last word, "case".

## What this entry does

Running `main.py` writes exactly that one joke line to `/output/entry.txt`
and nothing else. The script uses only the Python standard library, makes no
network calls, and creates the output directory first if it is missing, so it
runs cleanly on a fresh machine. The joke text lives in a single `JOKE`
constant at the top of the file, which keeps the output deterministic: every
run produces the same 135-character line, byte for byte.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## Research behind the joke

The joke is built from real robot-vacuum features explored in depth: the
Roborock Saros Z70's OmniGrip arm that picks up and relocates socks and shoes,
iRobot's Smart Mapping that learns every room, and app alerts that log and
photograph what the vacuum found. The twist — "building a case against me" —
turns those everyday features into police work. Full research notes:
`references.md` in the project folder (23 sources across the US, UK, Japan,
Spain, Latin America, Germany/France and China, covering robot vacuums,
smart-home gadgets, robot cafes, self-driving cars, and one-liner craft).

## License

MIT — see [LICENSE](LICENSE).
