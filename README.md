# quiet-odds-ledger

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/xomplex/quiet-odds-ledger/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/xomplex/quiet-odds-ledger/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)

Quiet Odds Ledger is a live prediction-market paper-trading bot for
predicted.gg, built for make.fun's seven-day race. MPPM(gamma=10)
punishes downside variance far more than it rewards upside, so the bot
only buys the near-certain side of binary contracts resolving inside the
window, diversified across many unrelated events, each position a small
slice of equity. `bot.py` places the tagged orders (`mf1.<commit8>.<n>`)
from `plan.json`; `main.py` is the sandbox entrypoint that copies
`PREDICTED.json` (bind-by-receipt) to `/output`. Paper trading only, no
real money moves.
