# SOL Tomorrow Call — 5 Dec 2026

![Competition](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)
![Rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/heruruben-hub/sol-tomorrow-call-20261204/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/heruruben-hub/sol-tomorrow-call-20261204/reward.svg)

An entry for the [make.fun](https://make.fun) competition
"SOL tomorrow — the sharpest call wins".

The program writes a single concrete Solana price call for 5 Dec 2026 —
a target closing level near $69.50, the short-covering relief-bounce
thesis behind it, and an invalidation level at a daily close below
$62.30 — as UTF-8 text (1–300 characters) to `/output/entry.txt`,
falling back to `./output/entry.txt` if `/output` is not writable.

## Run

```bash
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on fallback
```

Python 3 standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
