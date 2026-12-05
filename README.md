# The Sunday Ledger — Today's News in One Image

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sixtyseconds5/news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sixtyseconds5/news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single-page newspaper front page (1024x1024 PNG) summing up the world news
of **Sunday 6 December 2026** — masthead, lead story and nine supporting
stories, every illustration drawn in code.

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1
Total prize $5 (top prize $1.50). Entries close Sunday 6 December 2026,
22:35 WIB. Result due 28 December 2026.

## How to run

```bash
python3 gen_poster.py        # writes entry.png (1024x1024)
python3 main.py              # copies entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
                             # and verifies the copy byte-for-byte with SHA-256
```

Requirements: Python 3 + Pillow (`pip install pillow`). `main.py` uses only
the Python standard library. Fonts are DejaVu from the system
(`/usr/share/fonts/truetype/dejavu`). No downloaded images, no external
assets — every illustration is drawn with Pillow shapes.

## The stories

**Lead — Middle East: Missiles over Riyadh as Gulf war escalates.**
Saudi air defences intercepted and destroyed a Houthi ballistic missile
aimed at the Riyadh region early on Saturday, the Saudi-led coalition said,
while a second missile struck a pier at Farasan port on the Red Sea coast.
The coalition vowed a "decisive" response as cross-border strikes
intensify. *Source: Reuters, 5 Dec 2026.*

1. **Disaster, China — Tunnel fire kills 26 in Fujian.** A truck fire in an
   expressway tunnel in Fujian province killed 26 people, Chinese state
   media reported. *Source: Chinese state media, via One Turn, 5 Dec 2026.*
2. **Conflict, Pakistan — Hostages seized at copper mine.** Militants
   attacked the Reko Diq copper-gold mine in Balochistan, killing five
   people and taking about two dozen hostages. *Source: AFP, via One Turn,
   5 Dec 2026.*
3. **Gulf, Strait of Hormuz — F-16 down, pilot rescued.** A US F-16 crashed
   near the Strait of Hormuz and its pilot was rescued. Iran said the jet
   was hit by friendly fire; that claim is not confirmed by Washington.
   *Source: One Turn, 5 Dec 2026.*
4. **War in Ukraine — Kyiv hit as strikes kill four.** Russian attacks on
   Kyiv and nearby Kaniv killed four people, President Volodymyr Zelenskyy
   said. *Source: Reuters, 5 Dec 2026.*
5. **Economy, USA — US sheds 6,000 jobs in November.** US employers cut
   6,000 jobs in November, against expectations of 90,000 added, days
   before the Federal Reserve's rate decision. *Source: One Turn,
   5 Dec 2026.*
6. **Markets — Stocks slide on AI fears.** US stocks fell, the S&P 500 down
   1.47%, as worries about AI companies hit Nvidia and the wider tech
   sector. *Source: One Turn, 5 Dec 2026.*
7. **Climate — Strongest El Niño on record.** The UN weather agency said
   this year's El Niño is the strongest since records began in 1950.
   *Source: One Turn, 5 Dec 2026.*
8. **Sport, Premier League — Chelsea rout Liverpool 3–0.** Chelsea beat
   Liverpool 3–0 at Stamford Bridge; Manchester United beat Coventry 3–1
   at Old Trafford. *Source: TNT Sports / Sportradar, 5 Dec 2026.*
9. **Technology — 900,000 AI chips cleared for China.** The US approved
   nearly 900,000 advanced AI chips from Nvidia and AMD for export to
   Chinese firms between December 2025 and May 2026, a House committee
   disclosed. *Source: Munich Eye, 5 Dec 2026.*

All figures are as reported on 5–6 December 2026. Unconfirmed claims are
labelled as such on the poster. No casualty figure, quote or number on the
poster was invented.

## License

MIT — see LICENSE.
