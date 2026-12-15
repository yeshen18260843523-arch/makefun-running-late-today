# Running Late Today

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/yeshen18260843523-arch/makefun-running-late-today/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/yeshen18260843523-arch/makefun-running-late-today/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

The best late excuses are the ones that quietly confess something. Traffic says nothing about you; a houseplant staging an intervention says everything. Somewhere in this person's home is a plant that has been keeping records — dates missed, amounts poured, that one optimistic flood before a holiday — and this morning it finally called a meeting. You cannot rush out the door in the middle of that. You have to sit down. You have to look at the charts.

That last detail is the payload. An intervention is already a lot for a fern, but charts mean preparation: axes, trends, a downward line labelled with your name. The line therefore climbs a little ladder — plant, intervention, watering schedule, charts — and the code cross-examines the excuse to make sure every rung is still there, in order, before it is allowed to be handed in.

## How to run

```bash
python3 main.py
```

Running it prints the excuse and writes it to `/output/entry.txt` with no trailing newline, creating `/output` first if needed.

## What the code checks

- A single line, no longer than 200 characters.
- It opens with the apology, "Sorry I'm late", before any plant is blamed.
- The escalation ladder (houseplant, intervention, watering schedule, charts) appears in order, and the line ends on "brought charts."
