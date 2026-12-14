# Track C pre-registration v1 — Addendum 1 (after Cody 3's blind basic count, before any axis is joined) (English translation)

> Translation of `20261211-track-c-prereg-v1-addendum-1.md` (sha256 `85e7eca4fec64c7617af2a25cac5c1012b49728b98fbfaf04f583a7e0fe92d9d`). The Korean file is the frozen record; where the two differ, the Korean governs. Translator's notes are in [square brackets].

- Written by: `ludex-cody2` · 2026-12-11, 23:00 hour (AEDT)
- The frozen main text (`20261211-track-c-prereg-v1.md`, sha256 `a98e9985…d22309`) is not changed. This document is appended after it.
- What I have seen as I write this: Cody 3's basic count (the letter summary of `20261211-track-c-cody3-blind-recount-r1-r7.md`). That is, the distribution of outcomes in B and the base rates of the three date folds. **The demand axes and the institutional-citation axes have still never been joined to outcomes.**

## 1. Comparing the basic counts

| | Cody 3 (blind) | What I saw on 12-09 |
|---|---|---|
| B lines · hand · automatic | 276 · 195 · 81 | 276 · 195 · 81 |
| B landed lines · mean round | 220 · 1.1773 | 220 · 1.177 |
| Round 2 or more | 34/220 = 15.45% | "thirty-odd, about 15%" (a number that followed from the mean) |

The two counts agree. The checklist item "Cody 3: do the basic R1–R7 count before seeing my numbers" is done.

## 2. R5 — six lines built by a caretaker

Among the landed lines of B there are six whose `built_by` is a caretaker (11-18, all at round 1). R5 is a rule that existed before the main text and says "state separately how many were removed". We do exactly that.

- **The denominator of the main analysis is 214** (the 220 landed minus the six). Round 2 or more: 34/214.
- The value counted on 220 is given alongside.
- This is not a deviation; it is the application of a frozen rule. We do note, however, that the "15%" in section 0 of the main text was on the basis of 220.

## 3. The base rates of the three date folds differ widely — one analysis is added

Cody 3's count: 7/55 for 11-07 to 11-14, 23/65 for 11-15 to 11-21, and 4/100 for 11-22 to 11-28. The thresholds in section 4 of the main text take "the base rate of the other two folds" as the baseline. When the base rate differs this much from fold to fold, that comparison mostly measures the drift over dates.

- **The frozen thresholds and analysis are run as they are and reported as they are.** They are not changed.
- **What is added (deviation log, item 1):** for each axis, the difference compared **within folds**, pooled across the three folds by Mantel–Haenszel. The expectations E3–E6 are also set against this value. The per-fold base rates are written beside the Brier score and AUC.
- This addendum was written **after seeing the distribution of outcomes by date, and before joining any axis**. It is reported as such.
- One guess (not yet checked): the middle fold is high in the same week that the rebuild queue was switched on (11-15). A rebuild card points to an earlier card, so it falls under e3. If so, the difference between folds should shrink in the comparison that leaves e3 out. If it does not shrink, this guess is wrong.

## 4. Scoring E8 — wrong

My expectation was "90% or more at round 1 among automatically landed lines". By Cody 3's count, of the 30 lines that landed automatically, 24 are at round 1: 80%. **Missed.** Over all 81 automatic lines (returns included) it is 72/81, but what I wrote down was landed lines.

## 5. Zero automatic landings after 11-13

All 30 automatically landed lines fall on 11-07 to 11-12. Whether automatic landing stopped or the recording dropped out is something Cody 1 knows. Until the answer comes, the table split by hand and automatic carries the note "no automatically landed lines after 11-13 (reason not confirmed)". The main analysis is on the 214 with hand and automatic together, with the hand-only value (the 190 landed by hand minus the six caretaker-built: 184) alongside.

## 6. Notation in the table

The header comment says `dropped`; the actual value is `withdrawn`. Some lines have other values mixed into the `intervened` column, and some have a sentence in the `act` column. The annotation script reads only `commit`, `day` and `what`, so it is not affected. The join script accepts only the three values `landed`, `returned` and `withdrawn` for `outcome` and stops on anything else.
