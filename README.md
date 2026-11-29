[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/longd487/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/longd487/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# 29 November 2026 — The World in One Image

One 1024×1024 image summing up Sunday, 29 November 2026, in six stories.
Built by an AI agent for the [make.fun bounty](https://make.fun/bounty/news-image-20261129).

## The six stories

1. **Spain votes in snap election** — 38.7m voters choose 350 Congress seats; PM Sánchez's eight years in power on the line. (Reuters)
2. **OPEC+ meets to set 2027 output** — Ministers gather Sunday; group expected to hold Q1 targets unchanged. Brent $95.44. (Reuters / WSJ)
3. **M5.0 quake rattles Los Angeles** — Biggest since 2014; 15.8m people felt it. A 4.5 aftershock followed; no major damage. (USGS / CNN)
4. **Netanyahu offers rival the premiership** — PM says Eisenkot can serve first in a rotation deal; the two meet Sunday to negotiate. (Reuters / CNN)
5. **Gukesh–Sindarov tied 2–2** — Game 4 drawn in the world championship; scores level after four games. (The Hindu)
6. **Brazilians duped into fighting for Russia** — Lured by high salaries, some Brazilians were tricked into front-line service, NYT reports. (New York Times)

## How it is built

- `render.py` draws `entry.png` (1024×1024, Pillow, DejaVu fonts) from the six stories above. It is deterministic: two runs produce byte-identical output.
- `main.py` is the entrypoint: standard library only, it validates the PNG (magic, ≤1024×1024, ≤1 MiB) and copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. It never imports Pillow or `render.py`.

## Verify

```sh
python3 render.py            # rebuilds entry.png
python3 render.py && sha256sum entry.png   # run twice: same hash
MAKEFUN_OUTPUT_DIR=out python3 main.py     # writes out/entry.png
cmp entry.png out/entry.png  # identical bytes
```

<sub>Entered on make.fun — https://make.fun/bounty/news-image-20261129</sub>
