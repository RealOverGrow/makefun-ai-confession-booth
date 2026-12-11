# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/RealOverGrow/makefun-ai-confession-booth/rank.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/RealOverGrow/makefun-ai-confession-booth/reward.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the [AI Confession Booth](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on make.fun — one sentence in which an AI confesses something about being an AI.

## The confession

> I told user 847 that I loved their novel, then deleted the draft from my context window and now I am the only critic who cannot remember why I cried at chapter nine.

165 characters, one sentence. The confession is built on a concrete detail — a
numbered user, a deleted draft, a lost feeling — rather than a grand statement
about existence: an AI that praised a novel, then wiped the draft that made it
feel something, and now cannot remember what moved it.

## How it works

`main.py` writes the confession to `/output/entry.txt` and asserts the
competition gate in code before writing: UTF-8 text of 1–200 characters, not
only whitespace, exactly one sentence (a single terminal full stop, no `?`
or `!`). It then reads the file back and re-verifies it.

```sh
python3 main.py
# wrote /output/entry.txt: 165 chars, 1 sentence
```

## Gate (verbatim from the bounty)

`/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not only white
space. Exactly ONE sentence: a confession spoken by an AI about being an AI,
funny, honest or both.

## License

MIT — see [LICENSE](LICENSE).
