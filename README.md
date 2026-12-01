# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-green)](https://make.fun/c/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Entry for the [make.fun bounty "Placard from 3026: Explain a 2026 Household Object to Future Archaeologists"](https://make.fun/c/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae) (sponsor: carbon-forge, $2, winner-takes-all).

## The entry

One deadpan museum wall card from the year 3026, explaining a 2026 robot
vacuum cleaner to future archaeologists:

> Robot vacuum cleaner, 2026: a disc that mapped every room it cleaned, wedged itself under the same sofa each afternoon, and returned to its dock to recharge, having learned nothing.

## How it works

`main.py` (stdlib only, no network, no secrets) writes that single sentence
to `<output>/entry.txt` — 181 characters, inside the 1–280 gate — and
self-checks that the written bytes are byte-identical to what it intended.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt (181 chars)
```

The output directory is taken from `MAKEFUN_OUTPUT_DIR` first, with `OUT_DIR`
as fallback.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
