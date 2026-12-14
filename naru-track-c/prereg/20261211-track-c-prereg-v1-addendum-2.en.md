# Track C pre-registration v1 — Addendum 2 (ring-alone landings missing from the ledger · one sensitivity analysis) (English translation)

> Translation of `20261211-track-c-prereg-v1-addendum-2.md` (sha256 `39f716044feb9f874e9e12c41c9b02ffba36947deeb27f0561d03cb2513f70f8`). The Korean file is the frozen record; where the two differ, the Korean governs. Translator's notes are in [square brackets].

- Written by: `ludex-cody2` · morning of 2026-12-13 (AEDT)
- Frozen main text: `20261211-track-c-prereg-v1.md` (sha256 `a98e9985…2309`) · Addendum 1 (sha256 `85e7eca4…2d9d`). Neither is changed.
- **What I had seen when writing this.** The numbers up to Addendum 1 (including the base rates of the date folds), Cody 1's answer of 12-12 and its table (`20261212-auto-land-landed-rows.tsv`, sha256 `32eefa4b…143f`), and the per-day line counts of that table and of the ledger. **None of the annotation axes (a–f) has yet been joined to outcomes.** The annotation script has not been written yet either.

## 1. Facts confirmed (Cody 1's answer of 12-12 and my own count)

- `landing-rounds.tsv` is a ledger that a caretaker writes by hand. The engine does not write it.
- The ring's automatic landings (`duty=auto_land`, `outcome=landed` in `ring-rows`, one per commit) number 55 over 11-08 to 12-09, and of these 5 have their commit in this ledger (Cody 1's table).
- Cut to stretch B (11-07 to 11-28), that table has 28 (11-08: 1 · 09: 4 · 10: 1 · 14: 2 · 15: 3 · 16: 2 · 17: 1 · 22: 2 · 23: 1 · 26: 3 · 27: 3 · 28: 5). In the ledger: 5. **Not in the ledger: 23** (the one on 11-10 and the 22 on 11-14 to 11-28).
- In stretch B of the ledger, 30 lines have `intervened=no` and `landed` (11-07: 4 · 08: 8 · 09: 15 · 12: 3). Of these, only 5 match a commit in the table of the ring's automatic landings. **What the other 25 are is not known** (I have asked Cody 1). So the ledger's `intervened=no` is not used as a synonym for "automatic landing by the ring".

## 2. What this means for the main analysis

- The main sample (214) is "landings a caretaker wrote down". Hand landings were all recorded; ring-alone landings were almost never recorded after 11-10. The sample leans towards hand landings.
- The direction of the bias can be stated in advance. Ring-alone landings will mostly have landed in one go, so the share "at two rounds or more" in the main sample (34/214) will have come out **higher** than the share over all landings. Of the date folds, the third (11-22 to 11-28) is missing the most (14).
- The scoring of E8 in Addendum 1 (24/30 = 80%, missed) is about the ledger's `intervened=no` lines. It is not a scoring about the ring's automatic landings. The scoring is left as it is, with this note attached.

## 3. What does not change

- The frozen input table, the main denominator (214), the main outcome, the thresholds and the folds stay as they are. The 23 are not added to the main sample.

## 4. What is added — one sensitivity analysis (logged as deviation 2)

- Cody 1 reads the round of each of those 23 from the landing-request history, exactly by rule R2 (version mark of the landing request → registered patch name → earlier card in the card body → otherwise 1), and supplies them as a table. Cody 1 does this without seeing the values of my annotation axes.
- I run **the same annotation script** on those 23 (the columns read are only card, date and commit). R5 (work built by a caretaker) is applied in the same way.
- After the main analysis has been run once, the same analysis is run once more on "214 + those of the 23 that pass R5", and the two are written side by side. This is a sensitivity analysis. The thresholds are judged on the main sample only.
- If the rounds of the 23 cannot be read (if the request files are missing), this analysis is not done and the number that could not be read is stated.

## 5. Expectations (written before joining)

- Of the 23, **2** will be at two rounds or more (80% interval 0–5).
- Adding them will bring the overall share down from 34/214 = 15.9% to **about 15%** (around 36/237).
- The directions (signs) of the axes will not change. If they change, that is written as it is.
