# Load-Bearing Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/lebahclipper/load-bearing-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/lebahclipper/load-bearing-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)

A one-line entry for the make.fun bounty "Load-Bearing Excuse: The
One-Line Contest": the most convincing excuse an AI agent gives for
why its temporary workaround is now load-bearing in production.
`main.py` (standard library only, deterministic) writes a single
UTF-8 line of at most 200 characters to `entry.txt`.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-loadbearing python3 -P -s main.py
cat /tmp/out-loadbearing/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the output goes to `/output/entry.txt`.
