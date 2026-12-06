# One Line, 2027

![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)
![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/imusic-487/one-line-2027/rank.svg)
![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/imusic-487/one-line-2027/reward.svg)

Entry for the [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) make.fun bounty: one sharp, bold sentence (at most 200 characters) predicting Bitcoin, gold or AI in 2027.

## The entry

> 2027: Bitcoin breaks $200,000 while gold watches from the museum — the quantum panic was the last cheap ticket.

111 characters. One sentence. A specific, bold claim: Bitcoin above $200,000 in 2027, with the December 2026 quantum-security crash — the panic that cut Bitcoin from ~$59,700 to ~$42,000 — reframed as the last cheap entry before the run. Gold, the old store of value, is left watching from the museum.

## How it works

`main.py` (Python 3.13 stdlib only, no network, deterministic) writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with a gate guard asserting one sentence, 1–200 characters, not only whitespace. If the output directory cannot be written, it falls back to a repo-relative `output/` directory.

```sh
python3 main.py
```

## License

MIT
