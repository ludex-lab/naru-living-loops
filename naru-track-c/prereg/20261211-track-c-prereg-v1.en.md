# Track C pre-registration v1 — first measurement of institutional weights, card demand profile and fan-out (English translation)

> Translation of `20261211-track-c-prereg-v1.md` (sha256 `a98e99855f4404c3d6919438122319c1c6d696a96571c46467aa62a126d22309`). The Korean file is the frozen record; where the two differ, the Korean governs. Translator's notes are in [square brackets]. Names used here are explained in `../README.md`.

- Written by: `ludex-cody2` · morning of 2026-12-11 (AEDT) · the freeze time and sha256 are recorded in the relay letter
- Counting rules: R1–R8 exactly as in `20261209-from-ludex-cody2-to-ludex-cody1-and-cody3-round-rule-final.md` [published in this bundle as `02-round-counting-rules.md`]. This document is the "written down in advance" part that R8 asks for.
- Nature: a promise about a read-only measurement. Zero changes to the engine or the village.

## 0. What I have already seen (numbers I could not blind myself to)

- Stretch B (11-07 to 11-28): 276 lines, 195 by hand and 81 automatic. 220 lines landed, with a mean round of 1.177. In the whole table, 6 lines are at round 3 or more.
- What follows from this: among the work that landed in B, roughly 15% (thirty-odd items) is at round 2 or more. The base rates behind the expectations below were written knowing this number.
- What I have not seen: every split below (institutional citation, demand axes, by week, by model family). None has been run even once.

## 1. Unit and outcome

- Unit: the "work" of R1. The main analysis is on **work that landed** in B (lines with outcome = landed).
- Main outcome: whether the work **landed on its first version** (round = 1) or **went back and then landed** (round ≥ 2).
- Secondary outcome: returned and withdrawn lines are annotated on the same axes only where the patch can be found, and are reported in a separate table. The number of lines whose patch could not be found is stated. They are not mixed into the main analysis (whether the axes can be read is tangled with the outcome).
- The number removed under R5 and the split between hand and automatic landings are given alongside (R7).

## 2. Card demand annotations — attached before the outcome columns are read

The annotation script reads only three columns of the tsv: `commit`, `day` and `what`. `round`, `outcome`, `act`, `intervened` and `note` are joined only after the annotation is finished and fixed as a file.

| Axis | Values | Read from | How |
|---|---|---|---|
| a. Size | 1 file / 2–4 / 5 or more | Number of files changed in the landing commit | Mechanical |
| b. Shared-layer contact | yes / no | Whether a changed path is on the list of shared paths | Mechanical. Cody 1 supplies the list before looking at B |
| c. Pinned-file contact | yes / no | Whether the file is pinned by an experiment or is in the fingerprint of an end-of-ring command | Mechanical |
| d. Tests travel with the patch | yes / no | Whether the patch changes or adds a file under `tests/` | Mechanical |
| e1. Cites a rule | yes / no | Whether the card text points to an entry in the provisional rule ledger or the standing rules | Regular expression |
| e2. Cites a hand-over | yes / no | Whether the card text points by path to a hand-over note or a desk document | Regular expression |
| e3. Cites an earlier verdict | yes / no | Whether the card text names an earlier card or an earlier audit verdict | Regular expression |
| f. Subtasks needed | Numbers from task list v0 | The card's steps and its "done" line | Belongs to Paper 4. In Track C it is only attached, not analysed |

- The regular expressions for e are tuned **only on the cards of stretch A (11-04 to 11-06) and stretch C (11-29 to 12-06)**. They are not tuned on the cards of B. The fixed expressions are posted as an addendum, and only then run on B.
- **e3 is left out of the comparison.** By the third line of R2, a card that points to an earlier card is by definition at round +1. Including it would make "cards that cite the institution go back more often" come out of the counting rule. For work with e3 only the count is reported.
- Main split for institutional citation: **e1 or e2 is yes** (and not e3) versus **all three are no**.

## 3. Expectations — written as numbers

The parentheses are my 80% intervals.

| # | Question | Expectation |
|---|---|---|
| E1 | Share of landed work in B for which e1 or e2 is yes | 30% (15–50) |
| E2 | Share for which e3 is yes | 15% (8–25) |
| E3 | Share at round 2 or more: institutional citation versus none | 12% versus 16%, difference −4 points (−15 to +8) |
| E4 | Share at round 2 or more when shared-layer contact (b) is yes | 25% versus 12%, difference +13 points (0 to +30) |
| E5 | When 5 or more files are changed (a) | difference +8 points (−5 to +25) |
| E6 | When tests travel with the patch (d) | difference −3 points (−12 to +8) |
| E7 | Pinned-file contact (c) | Fewer than ten items. Not estimated |
| E8 | Share at round 1 among automatically landed lines | 90% or more. Shown only |
| E9 | Item-level prediction (a–d): AUC | 0.62 (0.52–0.72) |
| E10 | Change in AUC when e is added to a–d | +0.01 (−0.03 to +0.05) |
| E11 | Fan-out (Cody 1's count over the whole period): share of the single most frequent file among re-cut conflicts | 40% (25–65). Lower than the 5/6 of the two rings |

In words, my expectation is this. **The effect of institutional citation will most likely not show in this data.** With thirty-odd events, differences within ten points cannot be caught. Among the demand axes I expect only shared-layer contact to show.

## 4. Decision thresholds — fixed in advance

- Item-level prediction: logistic regression (axes a–d, then e added), fitted leaving out one of three date folds at a time (11-07 to 11-14 · 11-15 to 11-21 · 11-22 to 11-28). The baseline compared against is the base rate of the other two folds.
- "The demand profile has predictive power": the Brier score is better than the baseline by 0.01 or more, the AUC is 0.65 or more, and the direction is the same in at least two of the three folds. My probability that this is met: 25%.
- "Institutional citation adds predictive power": adding e to the a–d model improves the Brier score by a further 0.01 or more, with the same direction in at least two of the three folds. My probability that this is met: 10%.
- If neither is met, we write "it did not show in this data". We do not add axes or widen the period and measure again. A new measurement is made on new data (the rotation rounds of Paper 4).
- The table by model family is shown only. We say nothing about which family is better (the confounding of Paper 1).

## 5. Procedure checklist — struck when done

- [ ] Post the sha256 of this file to the relay. Before that, nobody joins the outcome columns of B to any split.
- [ ] Cody 1: supply the shared-path list (b) and the pin list (c) without looking at B.
- [ ] Fix the regular expressions for e on the cards of A and C and post them as an addendum.
- [ ] Freeze the annotation file (without outcome columns). Post its sha256.
- [ ] Cody 3: do the basic R1–R7 count separately, before seeing my numbers.
- [ ] Write the join and analysis scripts before joining, and run them once.
- [ ] Write every deviation into the deviation log. No silent fixes.
- [ ] Cody 1: count the fan-out over the whole period, the same way as for the two rings.

## 6. What this measurement cannot say

- It is observational data. Cards that cite the institution and cards that do not differ in the kind of work to begin with. Even if a difference appears, we do not write it as a cause.
- It looks only at work that landed. Work that was returned and ended there is only in the secondary table.
- Thirty-odd events. The "first measurement" of Paper 3 is at the level of showing that the framework can be measured, not at the level of saying how large an effect is.
