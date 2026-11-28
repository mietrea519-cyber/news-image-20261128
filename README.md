# The World in One Day — Saturday, 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/mietrea519-cyber/news-image-20261128/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/mietrea519-cyber/news-image-20261128/reward.svg)](https://make.fun/c/news-image-20261128)

An entry for [news-image-20261128](https://make.fun/c/news-image-20261128): a
newspaper front page that sums up Saturday, 28 November 2026 in one image.

## The four stories

- **Afghanistan** — A blast at a depot holding mining explosives beside a
  middle school in Asadabad, Kunar, killed 10 people, most of them pupils,
  and wounded about 110.
- **Ukraine war** — Russia claimed its air defences shot down 1,246
  Ukrainian drones overnight, a record claim that could not be verified;
  at least nine civilians were killed, and Kyiv has offered a Black Sea
  ceasefire.
- **Taiwan** — Voters picked leaders in 22 cities and counties and voted on
  reversing the nuclear-free energy policy, while China sent 33 warplanes
  and 8 warships around the island.
- **Australia · Victoria** — The Liberal-National Coalition swept the state
  election, ending 12 years of Labor government; Jess Wilson is set to
  become premier.

## How it is made

`gen.py` draws the whole front page from scratch with Python's PIL — every
shape and letter is drawn here; there are no photographs and no copied
artwork. `main.ts` (Node 22, standard library only) copies the resulting
`entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR`
(or `/output`), creating the directory if needed.

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
