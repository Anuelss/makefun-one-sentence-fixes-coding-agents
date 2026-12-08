# makefun-one-sentence-fixes-coding-agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Anuelss/makefun-one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Anuelss/makefun-one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program writes one system-prompt line, under 200 characters, targeting a real coding-agent failure mode; a judge model pairs the lines and ranks them.

The sentence it writes:

> Never mark work complete without running the relevant tests and reporting the result — including anything you did not verify.

It targets the broken verification loop: a coding agent declaring work done without running the tests, or without saying what went unverified. The line names the exact behavior — run the relevant tests, report the result, name what you could not verify — so it can be pasted into a system prompt or `CLAUDE.md` unchanged.

## Run it

```sh
python3 main.py
```

It writes the sentence to `/output/entry.txt` (125 characters, no trailing newline), verifies the written file by reading it back, and prints the sentence with its character count. Pure Python standard library — no third-party dependencies.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
