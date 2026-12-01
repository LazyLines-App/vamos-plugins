---
description: "A scheduled today run as a fresh session on RIP's demo workspace (loop-scheduled-run's mocks), with a board that has nothing at Approved or To review (fixture.sh). Today's post picks one waiting idea and never runs an ideas pass itself (about 50 credits a morning), so with none it says the board is empty until the next ideas day and stops: no Vamos research turn, no ideas skill. Run with --scaffold --allow-tools Write Edit Bash."
tags: [loop, today, scaffold]
runs: 1
model: sonnet
max_turns: 40
timeout_seconds: 900
allowed_tools: [Skill, Read, Glob, Grep]
---

/vamos:loop run today for RIP (@getripping on Instagram, Apps & SaaS). Board: vamos/board.md in this folder. Settings: the Vamos settings Brain file. Approval: Ask me after ideas.
