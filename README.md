# Wednesday 25 November 2026 — The World in One Day

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b74-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b74-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image that sums up Wednesday 25 November 2026: **50 stories, 10 regions**,
every one dated that day. Numbers variant — the day's most extreme figures
lead the page.

## The three biggest stories

1. **Trump tariffs hit 14 partners** — USTR proposes duties after an 8-month
   probe: China 20%, EU 15%, Vietnam 20%, India 17%, Indonesia 18%.
2. **Kospi crashes 6.2% in the AI rout** — Kospi 4,697.51, down 308.52;
   Samsung −9.87%, SK Hynix −11.05%; foreigners sold ₩1.95tn.
3. **First foreign astronaut on Tiangong** — Shenzhou-24 lifts off 08:18
   Beijing and docks 11:56; Pakistan's Muhammad Zeeshan Ali, 40, boards
   China's station for 5–10 days.

Then 10 more cards (Bogor gold mine, Cairo tanker fire, Cartagena hostages,
Gaza, Solomon Islands pact, Iowa blast, Abrego Garcia in Madrid, Macy's
parade, US GDP +4.3%, Sudan strikes) and 37 more stories in ALSO, a world map
with numbered pins 1–13, a UTC timeline of six milestones, a region bar whose
segments add up to 50, a HOW SURE legend
(C = confirmed, R = reported, CL = claim) and a DATE CHECK box listing what
happened on other days and was left out.

## How it is built

- `gen.py` draws `entry.png` (1024×1024) with PIL at build time.
- `main.py` is standard-library only: it copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR/entry.png`. The grader runs stdlib-only with no network.

## Sources

Reuters, AP, Xinhua, CNN, BBC, Al Jazeera, Korea Exchange, USTR, pm.gov.au,
DFAT, NWS. All facts are events of, or first reported on, 25 November 2026.
