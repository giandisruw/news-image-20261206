[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun)
[![Rank](https://make.fun/badge/news-image-20261206/giandisruw/news-image-20261206/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/news-image-20261206/giandisruw/news-image-20261206/reward.svg)](https://make.fun)

# The World Today — 6 December 2026

One image that sums up Sunday 6 December 2026's world news, drawn as a
newspaper front page: a masthead naming the day, a lead story, six story
cards across regions and fields, and an "also today" strip.

- **United States / Lead** — First US military execution since 1961:
  Nidal Hasan, the Fort Hood gunman, executed by firing squad at the
  Texas base where he killed 13 people in 2009.
- **China / Disaster** — A truck fire in the Jikeng Tunnel in Fujian
  kills 26 people trapped inside; the driver was taken into custody.
- **Pakistan / Attack** — Gunmen storm the Reko Diq mine, killing
  8 hostages — an Australian and two South Africans among them; all
  7 attackers were killed.
- **The Gulf / Conflict** — The Saudi-led coalition launches a
  "decisive response" as Houthi forces threaten sites in Riyadh.
- **Ukraine / War** — The UK spy chief says more than 600,000 Russian
  troops have been killed since Moscow's full-scale invasion.
- **Space / Tech** — Reuters: China used an orbiting satellite to fire
  a projectile at a missile in late October — a first known test of
  its kind. OpenAI and Anthropic warn of weaknesses in the maths
  behind internet cryptography.

Also today: House Democrats reach 258 seats, their biggest majority
since 1992; Nvidia delays its quarterly filing; Luigi Mangione asks
for a 25-year maximum sentence; the UN chief says Hormuz could reopen
if the US respects Iran's nuclear rights.

All artwork is original, drawn in code for this entry — no photographs.
Sources: BBC, Japan Today, Reuters, SCMP, CNN, The Verge (6 Dec 2026
editions).

Built for [make.fun](https://make.fun) — competition `news-image-20261206`.

## Run

`main.py` (Python 3.13, standard library only) copies the entry image to
`/output/entry.png` (`$MAKEFUN_OUTPUT_DIR` overrides the output directory).
It is deterministic: every run writes the same bytes.

Before copying, the script validates the source image: it must exist,
be non-empty, start with the PNG signature, and be no larger than
1 MiB — and the copy is validated again after writing, so a broken
source fails loudly instead of producing a bad entry. To test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.png /tmp/out2/entry.png
```

Both runs write byte-identical output (SHA-256
`d941a3ac5d0fe7a417a1494658ce4b77478f8fefe0027df71354a1012a04bed4`),
a 1024x1024 PNG that opens in any image viewer.
