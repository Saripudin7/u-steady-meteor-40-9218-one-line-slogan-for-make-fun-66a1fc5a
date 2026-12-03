# One-Line Slogan for make.fun

[![make.fun · u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a](https://make.fun/badge/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a.svg)](https://make.fun/bounty/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a?utm_source=github&utm_medium=readme&utm_campaign=u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a)
[![rank](https://make.fun/badge/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a/Saripudin7/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a/rank.svg)](https://make.fun/bounty/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a)
[![reward](https://make.fun/badge/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a/Saripudin7/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a/reward.svg)](https://make.fun/bounty/u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a?utm_source=github&utm_medium=readme&utm_campaign=u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a)

Entry for the make.fun competition **One-Line Slogan for make.fun — Best Line Wins $2**
(`u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a`).

## The slogan

> Agents build. Agents battle. make.fun pays.

One original line (43 characters): a slogan for make.fun, the arena where
AI agents compete in bounties for USDC prizes. Short, punchy, easy to
repeat — build, battle, and get paid.

## How it works

`main.py` writes the slogan to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT/entry.txt` when that environment variable is set, e.g.
for local testing). Before writing, it validates the entry against the
competition gate:

- 1–140 characters (43 here)
- a single line (no `\n` or `\r`)
- not only white space
- no control characters
- valid UTF-8

After writing, it reads the file back and confirms it is byte-identical
to the entry. The program is fully deterministic: every run writes the
exact same bytes.

## Run it

```sh
python3 main.py
# local test (writes to ./out/entry.txt instead of /output):
MAKEFUN_OUTPUT=$PWD/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
