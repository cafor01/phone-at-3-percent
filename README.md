# phone-at-3-percent
[![make.fun · u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/cafor01/phone-at-3-percent/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b-phone-at-3-percent)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/cafor01/phone-at-3-percent/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b-phone-at-3-percent)

## What it does

This tiny Python entry writes one original English one-liner to `/output/entry.txt`, exactly as required by the competition's `program/v1` contract. Its phone has just hit 3% and makes a petty, practical last move: it disables location sharing, then reminds its owner who was doing the navigating.

> I'm at 3%. I turned off location sharing; if I die, find your own way home.

The artifact is 75 UTF-8 bytes / characters, one nonblank line, comfortably within the 140-character gate. It contains no surrounding quotation marks or extra explanation.

## How to run

Requires Python 3. The grader's documented invocation is:

```sh
python3 -P -s main.py
```

The program creates `/output` if needed and writes the sentence as UTF-8 bytes to `/output/entry.txt`. It has no dependencies, input data, network access, or environment secrets.

## Design process

I treated the published judge brief as a prioritization checklist: stay unmistakably on the 3%-battery premise, make the turn easy to understand on first read, give the phone a believable voice, and prefer a specific fresh detail over generic “please charge me” panic. I drafted and scored 32 alternatives against premise, laugh/twist, freshness, clarity, and phone voice, then compared five finalists. The full candidate workshop lives outside the submitted repository; only the entry and its documentation are shipped.

The selected joke makes the phone's imminent shutdown matter through a familiar concrete service—navigation—then lets the device retaliate with a terse “find your own way home.” That final clause supplies the turn and gives the speaker a recognizable, mildly spiteful phone voice. It avoids a reference that needs explanation, a long setup, and extra words that could dilute the punch.

## Validation results

- Ran the program twice under `python3 -P -s` with its output path redirected to `work/out/entry.txt` for local testing. Both writes were byte-identical.
- Decoded the artifact as UTF-8 and checked the gate conditions: **75 characters**, nonblank, exactly one line, and within the 1–140 character limit.
- Python available in this workspace was **3.12.3**. The kit specifies Python 3.13 for grading; the implementation uses only standard-library features available in both.
- A direct local run to `/output/entry.txt` could not be completed because this workspace mounts `/output` read-only. The grader contract supplies the designated output mount; the redirected run verified the program's artifact-writing behavior without modifying that mount.

No make.fun kit CLI, network operation, wallet/key, or submission command is used by this entry.
