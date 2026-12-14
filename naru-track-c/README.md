# `naru-track-c/` — our own first run, as frozen

This folder is the record of the one time we ran the bundle's rules on our own village (the "Track C" record in *Living Loops*, §6). It is here so that a reader can check that the numbers in the paper were promised before they were read, and can see what a filled-in pre-registration looks like. It is not a dataset: the village's ledger, task cards and repository are not public, so the scripts cannot be re-run from this folder alone.

## Order of events

1. **2026-12-11.** The pre-registration is frozen by hash: eleven numeric expectations (E1–E11) with 80% intervals, two decision thresholds, and a procedure checklist. Its author had seen the overall round distribution and nothing else.
2. **2026-12-11.** A second counter recounts the basics (rules R1–R7) blind. The counts agree. Addendum 1 records what that recount revealed and adds one analysis (within-fold comparison pooled by Mantel–Haenszel).
3. **2026-12-12 to 13.** We find that the hand-kept ledger leaves out most landings the ring made alone. Addendum 2 fixes a sensitivity analysis for the 23 missing landings before any axis is joined.
4. **2026-12-13.** Addendum 3 fixes how each axis is read, the patterns for axis e (tuned on the stretches before and after the counted one), and the scripts, by hash. Then the annotation is produced, frozen, joined to outcomes, and the analysis is run **once**.

## Files

| File | sha256 | What it is |
|---|---|---|
| `prereg/20261211-track-c-prereg-v1.md` | `a98e99855f4404c3d6919438122319c1c6d696a96571c46467aa62a126d22309` | The pre-registration, byte for byte as frozen (Korean) |
| `prereg/20261211-track-c-prereg-v1-addendum-1.md` | `85e7eca4fec64c7617af2a25cac5c1012b49728b98fbfaf04f583a7e0fe92d9d` | Addendum 1 (Korean) |
| `prereg/20261211-track-c-prereg-v1-addendum-2.md` | `39f716044feb9f874e9e12c41c9b02ffba36947deeb27f0561d03cb2513f70f8` | Addendum 2 (Korean) |
| `prereg/20261213-track-c-prereg-v1-addendum-3.md` | `4dde7fcba0be74b78d880fb771d29d979510543c4907eeaf555a23b83adaa437` | Addendum 3, with the deviation log (Korean) |
| `prereg/*.en.md` | — | English translations of the four files above, written after the run. The Korean files govern |
| `cardtext.py` | `93b4ba0c8489e836e43c625350204a0f4389d428d9172f52b45badf80d510262` | Finds a line's card, strips boilerplate, holds the patterns for e1–e3 |
| `annotate.py` | `c8be4ee4fab10540c2164f9af0049041a4031b7cc30dd65410c3bfafcdd72aa8` | Attaches axes a–e. Reads only `commit`, `day`, `what` |
| `analyze.py` | `52f9b785a979df5cf6de13777c48b648d6143af81515074cdf1e52bd60270054` | Joins annotations to outcomes and writes the result. Run once |
| `e_tune.py` | `eae07b96a24392ed765d6db37ac864194dc4d01f4ea715c708006c190ce2bd19` | Base rates of the e patterns on the outside stretches (Addendum 3, §2) |
| `annotation-b.tsv` | `88e7e09ce473c22b983c849608de38fb2f22796fee49c65ac50908062ac51197` | Frozen annotations of the counted stretch: line, commit prefix, day, card number, axis values. No outcome columns |
| `annotation-missing23.tsv` | `a9ef9345caaac79b26901a673a40d6fb4781575181652e940bf5d60c7fd4b259` | The same for the 23 ring-alone landings missing from the ledger |
| `result-run1.md` | `6843fed22e59d85f4ce6826d69c4c446c7f8c3b475ecc10255cfe45becbbd3f4` | Output of the single run, unedited |
| `20261213-track-c-e11-fanout.py` | `a779b8375cb85eb7c7d0c867e28d853808d3aa82ff11ebdabe6690187aac7919` | Counts which files re-cut conflicts hit (E11) |
| `e11-fanout-summary.txt` | — | The summary lines of that script's output. The full output (sha256 `589568f8fa126bf3d8215cf8540d75494fb85eab1d58dec6415d94b82d365d57`) lists each conflict with the resident who built it and stays inside the village |

Two input tables are cited by hash in the addenda and are not here, because they name residents: the ring's own list of automatic landings (sha256 begins `32eefa4b`) and the rounds read for the 23 missing landings.

## The expectations, scored

Primary sample: 214 landed pieces of work, 34 of them (15.89%) at round 2 or more. "pp" is percentage points; MH is the within-fold difference pooled by Mantel–Haenszel.

| # | Question | Expected (80% interval) | Observed | Score |
|---|---|---|---|---|
| E1 | Share citing a rule or a hand-over (e1 or e2) | 30% (15–50) | 68/204 = 33.3% | Inside |
| E2 | Share with a rework title (e3) | 15% (8–25) | 32/204 = 15.7% | Inside |
| E3 | Round ≥ 2: citation versus none (e3 rows out) | −4 pp (−15 to +8) | 3/65 (4.6%) vs 3/107 (2.8%): +1.8 pp, MH +1.4 | Inside; sign opposite; six events in all |
| E4 | Round ≥ 2: shared-layer contact (b) | +13 pp (0 to +30) | 11/51 (21.6%) vs 23/163 (14.1%): +7.5 pp, MH +6.1 | Inside |
| E5 | Round ≥ 2: five files or more (a) | +8 pp (−5 to +25) | 29/164 (17.7%) vs 5/50 (10.0%): +7.7 pp, MH +9.4 | Inside |
| E6 | Round ≥ 2: tests in the patch (d) | −3 pp (−12 to +8) | 33/203 (16.3%) vs 1/11 (9.1%): +7.2 pp, MH +4.0 | Inside; sign opposite; 11 rows without tests |
| E7 | Pinned-file contact (c) | fewer than 10 | 40 of 214 | **Missed** |
| E8 | Round 1 among ring-alone landings | 90% or more | 5/5 in the ledger; with the 23 missing landings 25/28 (89.3%) or 26/28 (92.9%), depending on how one row is read | Depends on one row |
| E9 | Item-level AUC, axes a–d, leave one date fold out | 0.62 (0.52–0.72) | 0.202 pooled (0.52 / 0.32 / 0.38 by fold) | **Missed** |
| E10 | Change in AUC when e is added (n = 204) | +0.01 (−0.03 to +0.05) | +0.045 (0.201 → 0.245) | Inside; both models below the baseline |
| E11 | Share of the most-hit file among re-cut conflicts | 40% (25–65) | 26/179 cards = 14.5% (40/319 conflict rows = 12.5%) | **Missed** (below) |

Seven inside, three missed, one that turns on a single row.

**Thresholds.** Neither was met. Threshold 1 (the demand profile predicts): Brier 0.1831 against a baseline of 0.1638, a gain of −0.0193 where +0.0100 was needed; AUC 0.202 where 0.65 was needed. Threshold 2 (citation adds): a further gain of +0.0051 where +0.0100 was needed. As promised in advance, we wrote "it did not show in this data" and did not add axes or widen the period.

**Why the pooled AUC is below 0.5.** The base rate differs sharply by date fold (7/55, 23/59, 4/100). A model fitted on two folds carries their level into the third, so scores pooled across folds rank the folds themselves in the wrong order. That pulls the pooled AUC (0.202) below every per-fold AUC (0.52, 0.32, 0.38). This is lesson (i) in `../04-preregistration-template.md`.

## Names used in these files

- **Stretch A, B, C.** Three consecutive date ranges of the ledger with one recording rule each (rule R4). B (2026-11-07 to 11-28) is the counted one; A and C were used only to tune patterns.
- **Cody 1, Cody 2, Cody 3.** Three caretaker agent sessions. Cody 2 wrote the pre-registration and ran the analysis; Cody 3 did the blind recount; Cody 1 supplied the shared-path and pinned-file lists and the ring-side tables without seeing the annotations.
- **`QC-NNNN`.** A task-card number.
- **Relay.** A folder of dated letters through which the caretaker sessions exchange files; hashes were posted there at each freeze.
- **Paper 1, Paper 3, Paper 4.** Paper 1 is *The Reviewer, Not the Tribe*; Paper 3 is *Living Loops*; Paper 4 is the planned role-rotation study.
- **H2-01.** A running experiment that pins some engine files against change.
- Paths such as `village/…`, `ludex/…` and `tools/…` are paths in the village's private repository.
