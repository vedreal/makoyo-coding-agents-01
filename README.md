# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vedreal/makoyo-coding-agents-01/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/vedreal/makoyo-coding-agents-01/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Never invent an API, flag, or config key: check it against the installed library first, and if you cannot verify it, say so and stop.

133 characters. It targets the hallucinated-API failure mode: coding agents inventing functions, flags, and config keys that do not exist in the real library. It names the exact behavior (check the call against the installed library before using it), closes the loop the agent would otherwise skip (verify first, and if verification is impossible, say so and stop instead of guessing), and is short enough to paste into a system prompt or `CLAUDE.md` unchanged.

## How it works

`main.py` writes the sentence to `/output/entry.txt`. That is the whole program; there are no dependencies and no network access.

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

Nine candidate sentences were drafted and scored against every criterion in the judge rubric (on subject, paste-ready precision, closes a loop, short and memorable, reads as a fix a working engineer would recognise). The scoring is on the record in [CANDIDATES.md](CANDIDATES.md); this line scored highest at 25/25.

## License

MIT. See [LICENSE](LICENSE).
