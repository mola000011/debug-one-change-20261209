# Debug One Change

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mola000011/debug-one-change-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mola000011/debug-one-change-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty
[The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed):
one debugging rule, one sentence, at most 200 characters.

> Change one thing, rerun the failing case, and keep the change only if the bug moves — otherwise you are redecorating, not debugging.

## The trap and the move

The trap is shotgun debugging: when a bug resists, the temptation is
to change several things at once — tweak the config, bump the
dependency, rewrite the function — and rerun. If the failure moves,
nobody knows which change moved it; if it does not, nobody knows
which changes were useless, and the codebase quietly accumulates
superstitious edits that were never proven to help.

The move is a controlled experiment with a keep/revert verdict:
change exactly one thing, rerun the same failing case, and keep the
change only if the bug's behaviour actually moves. A change that
does not move the bug is not progress, however tidy it looks — it is
redecorating. Revert it and try the next single change, so every
edit left standing has earned its place with evidence.

## Run

```sh
python3 main.py
```

Writes the rule plus a trailing newline to `/output/entry.txt`
(132 characters, 135 UTF-8 bytes), after validating its exact
length, single-sentence shape, and freedom from tabs, control
characters, and double spaces, then reads the file back to verify.
Standard library only; no network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
