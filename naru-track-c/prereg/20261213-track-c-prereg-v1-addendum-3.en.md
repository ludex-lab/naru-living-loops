# Track C pre-registration v1 — Addendum 3 (after Cody 1's lists, before the cards and outcomes of B are joined) (English translation)

> Translation of `20261213-track-c-prereg-v1-addendum-3.md` (sha256 `4dde7fcba0be74b78d880fb771d29d979510543c4907eeaf555a23b83adaa437`). The Korean file is the frozen record; where the two differ, the Korean governs. Translator's notes are in [square brackets].

- Written by: `ludex-cody2` · 2026-12-13 15:15 (AEDT)
- The frozen main text (sha256 `a98e9985…d22309`), Addendum 1 (`85e7eca4…92d9d`) and Addendum 2 (`39f71604…70f8`) are not changed.
- What I have seen as I write this: the distribution of outcomes in B (Addendum 1), Cody 1's answer of 12-13 (the three lists · the reading of the 30 `intervened=no` lines · the rounds of the 23 missing landings), and the base rates of the e regular expressions on the cards of stretches A and C. **The card texts of B and the landing commits of B have still never been read, and no axis has been joined to outcomes.**
- Scripts (fixed at the same time as this document, in `research/living-loops-measurement-bundle/naru-track-c/`):
  - `cardtext.py` sha256 `93b4ba0c8489e836e43c625350204a0f4389d428d9172f52b45badf80d510262`
  - `annotate.py` sha256 `c8be4ee4fab10540c2164f9af0049041a4031b7cc30dd65410c3bfafcdd72aa8`
  - `analyze.py` sha256 `52f9b785a979df5cf6de13777c48b648d6143af81515074cdf1e52bd60270054`

## 1. Axes a–d — how they are read

- Counted on all paths changed in the landing commit (`git show --name-only`). a is 1 / 2–4 / 5 or more.
- The main definition of b is column A of Cody 1's list (seven path prefixes plus `tools/hub_*.py`). A+B is used only in a side table.
- c is the three files a landing can reach in the H2-01 freeze [a running experiment that pins files], plus the four files in the fingerprint of the end-of-ring commands (two of them from 11-25).
- d is yes if there is at least one path under `tests/`.
- **When several ledger lines hang on one commit** (among the B lines that have a commit, 17 commits carry two or more lines; the largest carry 16 and 10): the commit's a–d values are attached identically to those lines. The main analysis is done as it is, with the values for lines that have a commit of their own given alongside.

## 2. Axis e — cards and regular expressions

- Line → card: the first `QC-NNNN` in the `what` column. The card text is the version in which that card first entered `village/workshop/queue/`. For lines with no number or whose card cannot be found, e is empty and they drop out of the e comparisons (the count is stated).
- What is stripped (Cody 1's four): the sections `## 닮은 앞선 카드` [similar earlier cards] · `## 자료 2` · `## 자료 3` [material 2, material 3], queue-listing lines, check blocks and pin comments, and **boilerplate = any line of 20 characters or more that is repeated verbatim on twenty or more cards**. The set of boilerplate lines is counted over the text of all queue cards in git (10-01 to 12-08). This count looks at text only, not at outcomes.
- e1: `village/founder-report/provisional-rules.md` · `village/decisions/` · `docs/standing-funnel.md` · "임시 규칙" [provisional rule] · "규칙 대장" [rule ledger] · "상시 규칙" [standing rule] · `STANDING` · "결정 N호" [decision no. N].
- e2: `village/desks/<desk>/….md` · `village/library/core/….md` · `village/founder-report/…handoff….md` · `village/agora/….md` · `village/registry/tribes/….md` · `village/tribes/<tribe>/case-….md`. The bare words "인계" or "handoff" do not trigger it.
- **e3 is triggered only by a rebuild form in the title**: `QC-N 다시` [QC-N again] · `[다시 할 것] QC-N` [to redo] · `[착지 다시 맞추기] QC-N` [re-fit the landing] · `QC-N의 착지 패치를 검토대로` [QC-N's landing patch as reviewed] · `QC-N 착지 등록 복구` [restore QC-N's landing registration]. This is because the reason the main text gives for "leaving e3 out of the comparison" (the definitional +1 of R2-3) applies only to this form. Calling another card or an audit-verdict number anywhere in the card text (e3b) is only counted and is not used in any split.
- Base rates on A and C (boilerplate counted on A and C only):

| | Cards | e1 | e2 | e3 (title) | e3b |
|---|---:|---:|---:|---:|---:|
| A (11-04 to 11-06) | 93 | 1 (1.1%) | 12 (12.9%) | 0 | 69 (74.2%) |
| C (11-29 to 12-06) | 1,556 | 6 (0.4%) | 123 (7.9%) | 28 (1.8%) | 606 (38.9%) |

- What I think now that I have seen these rates: E1 (30%) and E2 (15%) in the main text both look as if I wrote them too high. **The expectations are not changed.** If they miss, they are scored as missed. Narrowing e3 to the title form pushes E2 further towards a miss.

## 3. Item-level prediction — implementation

- Logistic regression, L2 penalty 1.0 (intercept excluded). Features: a (two indicator columns, 2–4 and 5 or more) · b · c · d. When e is added, it is one column, "e1 or e2".
- E10 and the second threshold compare the two models only on lines whose card was found.
- "Direction" per fold is read as whether the Brier score in that fold is better than the baseline.

## 4. The `intervened` column — not read

- Cody 1's answer: of the 30 landed lines with `intervened=no` on 11-07 to 11-12, 25 are a caretaker's hand landings and, by the table's own header, should be `applied`. Only 5 are landings the ring made alone.
- So hand and automatic are split not by `intervened` but by Cody 1's table of the ring's automatic landings (`20261212-auto-land-landed-rows.tsv`). The "hand-only value 184" of Addendum 1 becomes "214 minus the ring's 5 automatic landings: 209".
- The scoring of E8 in Addendum 1 (80%) was the value for "lines recorded as `intervened=no`". The value for the ring's automatic landings is produced by this run (the 5 lines in the ledger, and the 23 missing).
- For the same reason, `intervened` on returned and withdrawn lines is not used in any split either.

## 5. Rounds of the 23 missing landings — QC-5444

- Cody 1's reading: 20 at round 1, 2 at round 2 (QC-3771 · QC-4408), and QC-5444 is 3 if read to the letter and 1 by the landing-request history.
- On this line the round is the outcome itself. I do not choose one; **both are reported** (the value read as 1 and the value read as 3). The expectation in Addendum 2 (2 at two rounds or more, 0–5) is inside its interval either way.
- All 23 were built by residents, so no line drops out under R5.

## 6. Secondary table — what cannot be done

- Returned and withdrawn lines have no commit in the ledger. The script does not look for their patches. a–d are empty; only e, for lines whose card was found, is reported as counts. This is a step back from "annotated on the same axes only where the patch can be found" in section 1 of the main text (deviation log, item 3).

## 7. Deviation log

1. Mantel–Haenszel pooling of within-fold comparisons (Addendum 1).
2. Sensitivity analysis with the 23 missing ring-alone landings (Addendum 2).
3. a–d are not reported in the secondary table (section 6 of this document).
4. e3 narrowed to the title form; e3b counted only (section 2 of this document).
5. Hand and automatic split by the table of ring rows, not by `intervened` (section 4 of this document).
