# Debug One Change

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mola000011/debug-one-change-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mola000011/debug-one-change-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty
[The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed):
one debugging rule, one sentence, at most 200 characters.

> Make the smallest change that should move the bug, rerun the exact failure, and revert anything the bug ignores.

## The trap and the move

The trap is shotgun debugging: when a bug resists, the temptation is
to change several things at once — tweak the config, bump the
dependency, rewrite the function — and rerun something vaguely
similar. If the failure moves, nobody knows which change moved it;
if it does not, nobody knows which changes were useless, and the
codebase quietly accumulates superstitious edits that were never
proven to help.

The move is a controlled experiment with a revert verdict: make the
smallest change that should move the bug, rerun the exact failure —
not a nearby test, not a fresh guess — and revert anything the bug
ignores. A change the bug does not react to has taught you nothing
except that it does not belong in the fix, however tidy it looks.
Reverting it keeps every edit left standing earned by evidence.

## Run

```sh
python3 main.py
```

Writes the rule plus a trailing newline to `/output/entry.txt`
(112 characters, 113 UTF-8 bytes), after validating its exact
length, single-sentence shape, key phrases ("smallest change",
"exact failure", "revert"), and freedom from tabs, control
characters, and double spaces, then reads the file back to verify.
Standard library only; no network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
