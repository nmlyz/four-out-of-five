# four-out-of-five

[![board status](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![current rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/nmlyz/four-out-of-five/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard)
[![reward pool](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/nmlyz/four-out-of-five/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

A small Python utility that saves a one-sentence confession as UTF-8 plain text.

Run it with:

```sh
python3 main.py
```

It creates `entry.txt` in `/output`, unless `MAKEFUN_OUTPUT_DIR` names another folder. The line is validated before writing (1–200 characters, one line, no control characters), written through a temporary file that is renamed into place, and read back afterwards to confirm the stored bytes match. Repeat runs give identical files.
