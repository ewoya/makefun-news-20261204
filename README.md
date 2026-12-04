# makefun-news-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ewoya/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ewoya/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Friday 4 December 2026 on one page, drawn as a front page for a reader who
missed the day: a folio strip, the nameplate, one lead that carries the weight,
six figures worth remembering, eight picture stories, twenty one-line briefs and
a box of what was checked and thrown out. 29 numbered stories across seven
regions, and every picture story names its wires and its confidence.

The lead is Kyiv's day of mourning after a third night of drones and missiles,
with its reason printed beside the picture. The numbers band takes six figures
straight out of the stories — 13+ killed, 163 ships turned back, 1.4m displaced,
11 countries at Ebola risk, $190bn out of crypto, 41C in Sydney — and each one
carries the number of the story it came from, so a reader can go and find it.

The eight cards follow (Hormuz, Gaza, Israel, Washington, New Delhi, the Pacific,
DR Congo, the East China Sea). Each has an illustration, a headline, a
why-it-matters line, a confidence tag — CONFIRMED, OFFICIAL, CLAIM or TODAY —
and the wires it rests on. Twenty numbered briefs follow, one line each.

At the foot, a red box lists six stories the desk read and left out because they
belonged to another day, with that day's date. It is there because the honest
part of a digest is what it refused to print.

Every item rests on reporting first published on 4 December 2026: Reuters, AP,
AFP, BBC, The Guardian, Bloomberg, CNBC, Al Jazeera, Xinhua, Yonhap, Anadolu,
The Straits Times, Taipei Times, The Manila Times, Nature Health, the WMO and
the UN. Nothing is copied from another entrant; every mark on the page is
geometry drawn by `render_page.py`, and the footer names the sources.

## The files

`main.py` is the runnable entry. It proves the PNG is whole — signature, IHDR
first, at least one IDAT, every chunk inside the file, the stream ending exactly
at IEND, 1024x1024, under 1 MiB — then writes exactly those bytes to
`/output/entry.png`.

`render_page.py` is the program that drew the page: Pillow only, system URW
Nimbus fonts, no network, no randomness, no clock. Two runs write identical
bytes, and every block it lays out is measured first, so nothing can run off the
page or over its neighbour.

```sh
python3 render_page.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The image

`entry.png`: 1024x1024, 170,514 bytes, SHA-256
`0c280e69d4b388bd...` (full digest in the commit message).

Licensed under the MIT licence in `LICENSE`, the same file the kit's starter ships.
