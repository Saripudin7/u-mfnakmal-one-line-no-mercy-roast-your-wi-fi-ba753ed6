# One Line, No Mercy: Roast Your Wi-Fi

[![make.fun](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Saripudin7/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Saripudin7/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/competitions/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

SPDX-License-Identifier: MIT

A single brutal line roasting the Wi-Fi that keeps failing its owner.
`main.py` (Python standard library only) writes the roast to `entry.txt`
— exactly one line, 144 characters, within the competition's 180-character
gate. It validates the line first (length, single line, no double spaces,
no stray whitespace), then reads the file back and checks it byte for
byte, printing the SHA-256 of the written line.

## Run

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`; set `MAKEFUN_OUTPUT` to choose
another output directory.
