[![make.fun badge](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/competitions/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/pumagin/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rank.svg)](https://make.fun/competitions/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/pumagin/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/reward.svg)](https://make.fun/competitions/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

# The Funniest Lazy One-Liner

An entry for the [make.fun competition "The Funniest Lazy One-Liner"](https://make.fun/competitions/u-pad1221-the-funniest-lazy-one-liner-f1153ad7).

## The line

> The remote fell behind the couch on Monday, and since then I've watched three whole shows on my phone rather than reach six inches to the left.

## How it works

`main.py` writes that single line (143 characters, one line, UTF-8) to
`entry.txt` inside the output directory:

- `MAKEFUN_OUTPUT_DIR` unset → `./out` (relative to the repo root)
- absolute path → used as-is
- relative path → resolved from the repo root

Run it with:

```sh
python3 main.py
```

The program never deletes or recreates the output directory; it only
creates it if missing and writes the one file.

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
