# makefun-news-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ewoya/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ewoya/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Friday 4 December 2026 on one page, drawn as a broadsheet for a reader who
missed the day. The masthead carries the date at display size and a census strip
counts the paper out before the reader starts: 41 numbered stories, 7 regions,
38 datelines, from war and diplomacy to money, energy, climate, health, justice
and sport.

A hero lead and two secondary leads carry the day's weight: Iranian strikes on shipping in
the Strait of Hormuz while Washington turned back 163 vessels; Kyiv's day of
mourning after a third night of drones and missiles; bitcoin at a two-year low
after US agencies urged a faster shift to post-quantum cryptography. Eight numbered
picture cards follow (Gaza, Israel, Washington, New Delhi, the Pacific, Brussels,
DR Congo, the East China Sea), then thirty numbered briefs, one line
 each, in two columns, each opening with its dateline.

Every item rests on reporting first published on 4 December 2026: Reuters, AP,
AFP, BBC, The Guardian, Bloomberg, CNBC, Al Jazeera, Xinhua, Yonhap, Anadolu,
The Straits Times, Taipei Times, The Manila Times, Nature Health, the WMO and
the UN. Nothing is copied from another entrant; every mark on the page is
geometry drawn by `render_page.py`, and the footer names the sources.

## The files

`main.py` is the runnable entry. It proves the PNG is whole — signature, IHDR
first, every chunk inside the file, the stream ending exactly at IEND, 1024x1024,
under 1 MiB — then writes exactly those bytes to `/output/entry.png`.

`render_page.py` is the program that drew the page: Pillow only, system URW
Nimbus fonts, no network, no randomness, no clock. Two runs write identical
bytes.

```sh
python3 render_page.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The image

`entry.png`: 1024x1024, 210,364 bytes, SHA-256
`72cc70d83fd2caefa7febf20cb20adb00eaa3eed957ea4fbedd5c0813c5411de`.

Licensed under the MIT licence in `LICENSE`, the same file the kit's starter ships.
