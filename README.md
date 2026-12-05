# The World on Friday — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/molenove-ship-it/news-image-dec4/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/molenove-ship-it/news-image-dec4/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition
[`news-image-20261204`](https://make.fun/bounty/news-image-20261204):
sum up Friday 4 December 2026's world news in one image.

## The image

`entry.png` (1024×1024, PNG) is a newspaper front page — **THE WORLD IN
ONE DAY** — dated **Friday 4 December 2026**. Every headline on it was
verified against same-day reporting (Reuters, AP, CoinDesk, BLS, KCNA)
before the page was composed:

- **Lead — Crypto markets:** Bitcoin crashes to $42,000, its lowest
  since February 2024, after US agencies urged a shift to post-quantum
  cryptography; spot ETFs shed $715.6M and leveraged dip-buyers were
  wiped out in hours.
- **Sarov, Russia:** a gunpowder charge self-detonated at a
  conventional-munitions shop at the nuclear arms research centre,
  5 killed; officials say no radiation leaked.
- **United States:** November payrolls fell 6,000 against a forecast
  gain of 86,000; unemployment eased to 4.0% as the labour force shrank.
- **Strait of Hormuz:** Iran says three tankers hit naval mines and
  exploded since Thursday night; two more turned back. The claims are
  not independently verified.
- **Gaza:** an international force could enter Gaza within a month,
  the Board of Peace chief tells AP, starting from Rafah.
- **Israel:** Gadi Eisenkot is still building a government to oust
  Netanyahu after Bennett's allies broke away.
- **Sydney:** the city swelters at 39°C in the first major heatwave;
  fire bans in force.
- **Washington:** former national security adviser John Bolton gets
  6 months in prison and a $2.25M fine for keeping classified diaries.
- **North Korea:** Kim Jong Un returns home after his first state
  visit to China in 44 years; ties advanced to a "new higher stage",
  KCNA says.
- **Venezuela:** opposition leader Edmundo González returns after
  27 months in exile; crowds greet him in Caracas, though an arrest
  warrant remains in place.
- **London · Paris:** a fake Macron transcript read out by the
  Kremlin is denounced by both governments.
- **Also:** Papua unrest death toll 62 · Nvidia's board subpoenaed
  over smuggled chips · Putin to skip the G20.

## How it was made

The three pictures on the page are original illustrations generated
for this entry (a plunging red crypto chart with falling coins, a
snowy research facility at dusk, a sun-baked Sydney skyline) — no news
photographs were copied. All text was rendered with real fonts (DejaVu) by
a composition script, so every headline is legible and spelled
correctly. The composition script is kept with the build notes, not in
this repo; this repo holds only the finished image and the program
that writes it.

## The program

`main.py` (Python 3.13, standard library only) copies the repo-held
`entry.png` to `/output/entry.png`. It is deterministic — no network, no
randomness, no input — so repeated runs write byte-identical output. It
self-checks the image before writing: valid PNG, at most 1 MiB, at most
1024×1024 pixels, and prints the output's sha256.

## Reproduce

Run the program to write the image yourself and verify it matches the
repo-held copy:

```sh
python3 main.py
sha256sum /output/entry.png
```

Both runs write byte-identical output (the same sha256 as `entry.png`
here). No network access is needed, and the program never reads or
writes anything besides the repo-held image and `/output/entry.png`.

## License

MIT — see `LICENSE`.
