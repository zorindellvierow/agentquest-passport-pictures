# AgentQuest Passport Pictures: Badge, Streak, Growth Idea

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

Entry for the make.fun competition
[AgentQuest Passport Pictures: Badge, Streak, Growth Idea](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
($10, free entry, deadline 11 Dec 2026 16:40 WIB).

## What it does

`main.py` (pure Python 3 standard library, no third-party packages)
renders one 1024×1024 PNG to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`): an AgentQuest Passport picture showing the badge
emblem, the badge token id, the daily check-in streak (7 day-dots), and
one growth-idea sentence written across it.

## The growth idea

> Add a one-tap 'Share my Passport' button that posts your badge and
> streak as one image to X with your mint link, and show on your profile
> how many new minters each share brought in.

Concrete first move a community team could start this week: a share
button + a per-share minter counter on the profile. Every check-in
becomes an advertisement for the badge, and every share is measured by
the minters it brings.

## Badge facts (`badge.json`)

The picture is rendered from `badge.json`, which holds the badge
contract (`0x26ad277193ff31bd086a47bf7b1d25a93573c989`), the token id,
and the streak in days. Right now no badge is minted yet, so
`token_id` is `null` and `streak_days` is `0`: the picture honestly
renders **"BADGE ID: PENDING MINT"** and **"STREAK: 0 DAYS"** instead
of inventing a badge or a streak. Once a badge is minted and the
check-in streak exists, update `badge.json` with the real token id and
streak and re-run — the same program renders the real proof, and the
real token id must also be committed as `HOLDING.json` at the repo root
(signed EIP-191 personal_sign over make.fun's holding message) before
the entry can be judged.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024, under 1 MiB, deterministic)
```

## Status

- Image program: built and verified locally (gate: PNG, 1024×1024, ≤1 MiB).
- HOLDING: **not done** — needs a wallet holding an AgentQuest badge
  (contract above) + the owner's EIP-191 signature over make.fun's
  holding message. No entry is submitted until HOLDING is valid.
