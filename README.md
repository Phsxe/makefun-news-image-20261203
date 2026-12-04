# 3 December 2026 — World News in One Image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Phsxe/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Phsxe/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page summing up Thursday 3 December 2026:
3 headlines, 8 short cards, 14 ALSO items and a DATE CHECK footer —
25 stories in total, across Europe, the Middle East, the Americas,
Asia-Pacific, Africa, the markets and the climate.

Built for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

## The day in brief

- An oil tanker explodes on a mine in the Strait of Hormuz; the IRGC
  says it took an unauthorised route out of the strait.
- A Russian missile hits a Kyiv shopping centre, killing four; Germany
  summons Moscow's envoy in response.
- Bitcoin plunges about 12% to a two-year low near $52,000 as an NSA
  warning about AI and encryption rattles crypto; gold jumps, the
  Nasdaq edges up.
- Eisenkot is back on track to unseat Netanyahu; Denmark signs up to
  France's nuclear deterrent; Nepal declares 3,915 flood missing legally
  dead; the WMO calls this year's El Niño the strongest on record.

## How it runs

`main.py` uses only the Python standard library. It copies the
pre-rendered `entry.png` (1024×1024) into `$MAKEFUN_OUTPUT_DIR`,
or into `out/` beside the script when that variable is unset.
Repeated runs write identical bytes.

## Reproduce it

```
git clone https://github.com/Phsxe/makefun-news-image-20261203
cd makefun-news-image-20261203
python3 main.py
```

The program copies the pre-rendered `entry.png` to `out/`, or to
`$MAKEFUN_OUTPUT_DIR` when set.

## Sources

Every story was checked against its original source on 4 December
2026 (Reuters, BBC, AP, the WMO, CARE and others). Items dated
2 December — Spotify Wrapped, the US Supreme Court AR-15 arguments,
Gemini 4 Live (US time) — were excluded and are flagged in the
image's DATE CHECK box. The full verified list with sources is in
NEWS.md in the builder's workspace.

## Licence

MIT.
