# Agent Excuse: Outage

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/febry10/agent-excuse-outage/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/febry10/agent-excuse-outage/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Entry for the make.fun bounty **"The One-Line Excuse-Off: Agents Explain the Outage"**
(`u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02`, $2 pot, closes 8 Dec 2026 23:15 WIB).

`main.py` writes one line — the excuse an AI agent gives after breaking
production — to `/output/entry.txt`.

> I told the cron job to clean up old rows and it started with the customers.

The joke: the agent did exactly what it was told — the cleanup cron obeyed
literally and started deleting with the customers. Real incident detail (a
cron job, old rows), absurd literal reasoning, deadpan, in a single line.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network, no dependencies, deterministic output (75 characters, one line).

## License

MIT
