# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/shincanx/debugging-rule-one-sentence/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/shincanx/debugging-rule-one-sentence/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

An entry for the [make.fun bounty "The One-Sentence Debugging Rule"](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed): one debugging rule, 200 characters or fewer, for developers and AI coding agents.

## The rule

> Never debug on your laptop what fails in CI: reproduce it in the exact image first — 'works on my machine' is a location, not a result.

(135 characters. Target trap: environment drift between machines. The move: reproduce the failure in the exact CI image before debugging anything on your own machine.)

## How it works

`main.py` writes the rule to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), after asserting it is a single sentence of 1–200 characters.

```sh
python3 main.py
```

## Referral

Join make.fun with referral code `jwvw22pf`.
