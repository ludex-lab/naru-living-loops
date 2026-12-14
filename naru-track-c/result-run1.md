# Track C - result of the single run

- ledger rows in segment B: 276 · outcomes: landed 220 · returned 54 · withdrawn 2
- landed 220 · R5 removes 6 · primary sample 214 · round>=2: 34 (15.89%)
- by fold: 7/55 · 23/59 · 4/100
- no landing commit readable (axes a-d empty): 0 · no card found (axes e empty): 10
- rows whose commit carries more than one ledger row: 66

## Shares (E1, E2, E7)

- E1 cites a rule or a hand-over (e1 or e2): 68/204 = 33.3%  (e1 18 · e2 60)
- E2 rework title (e3): 32/204 = 15.7%  · names another card anywhere (e3b, count only): 186
- E7 pinned-file contact (c): 40 of 214
- a: 1 file 9 · 2-4 41 · 5+ 164 · b 51 · b wide 151 · d 203

## Contrasts on the primary sample (E3-E6)

| contrast | with | without | crude diff (pt) | MH diff (pt) | by fold (with vs without) |
|---|---|---|---|---|---|
| E3 cites rule/hand-over (e3 rows out) | 3/65 = 4.6% | 3/107 = 2.8% | +1.8 | +1.4 | 2/19 vs 2/27 · 0/9 vs 0/22 · 1/37 vs 1/58 |
| E4 shared-layer contact (b) | 11/51 = 21.6% | 23/163 = 14.1% | +7.5 | +6.1 | 1/8 vs 6/47 · 10/17 vs 13/42 · 0/26 vs 4/74 |
| E5 five files or more (a) | 29/164 = 17.7% | 5/50 = 10.0% | +7.7 | +9.4 | 4/31 vs 3/24 · 22/47 vs 1/12 · 3/86 vs 1/14 |
| E6 tests in the patch (d) | 33/203 = 16.3% | 1/11 = 9.1% | +7.2 | +4.0 | 6/48 vs 1/7 · 23/58 vs 0/1 · 4/97 vs 0/3 |

Side rows (not thresholds):

| contrast | with | without | crude diff (pt) | MH diff (pt) | by fold (with vs without) |
|---|---|---|---|---|---|
| b wide (shared + village OS) | 25/151 = 16.6% | 9/63 = 14.3% | +2.3 | +3.6 | 3/28 vs 4/27 · 19/43 vs 4/16 · 3/80 vs 1/20 |
| e3 rework title (definitional +1) | 26/32 = 81.2% | 6/172 = 3.5% | +77.8 | +77.7 | 1/2 vs 4/46 · 23/27 vs 0/31 · 2/3 vs 2/95 |
| e2 alone (e3 rows out) | 3/58 = 5.2% | 3/114 = 2.6% | +2.5 | +2.0 | 2/18 vs 2/28 · 0/8 vs 0/23 · 1/32 vs 1/63 |
| E4 on rows with a commit of their own | 11/24 = 45.8% | 20/124 = 16.1% | +29.7 | +21.7 | 1/8 vs 6/47 · 10/14 vs 13/42 · 0/2 vs 1/35 |
| E5 on rows with a commit of their own | 26/98 = 26.5% | 5/50 = 10.0% | +16.5 | +10.6 | 4/31 vs 3/24 · 22/44 vs 1/12 · 0/23 vs 1/14 |

## Item-level prediction (E9, E10) - leave one date fold out

| model | n | Brier base | Brier model | gain | AUC | per fold gain | folds better |
|---|---|---|---|---|---|---|---|
| a-d (all rows with a commit) | 214 | 0.1638 | 0.1831 | -0.0193 | 0.202 | -0.0007 (AUC 0.52) · -0.0078 (AUC 0.32) · -0.0364 (AUC 0.38) | 0/3 |
| a-d (rows with a card) | 204 | 0.1658 | 0.1840 | -0.0182 | 0.201 | +0.0029 (AUC 0.62) · -0.0027 (AUC 0.36) · -0.0377 (AUC 0.37) | 1/3 |
| a-d + e (rows with a card) | 204 | 0.1658 | 0.1789 | -0.0131 | 0.245 | -0.0017 (AUC 0.56) · -0.0012 (AUC 0.42) · -0.0258 (AUC 0.53) | 0/3 |

- threshold 1 (demand profile predicts): gain -0.0193 (needs >= +0.0100), AUC 0.202 (needs >= 0.65) -> not met
- threshold 2 (citation adds): extra gain +0.0051 (needs >= +0.0100), AUC change +0.045 -> not met

## Hand and ring-alone landings (addenda 1-2, Cody 1 12-13)

- ring-alone landings recorded in the ledger: 5 · round 1: 5
- hand landings only: 34/209 = 16.3%
- with the six caretaker-built rows back in (220): 34/220 = 15.45%

## Sensitivity pass (addendum 2): primary sample plus the 23 ring-alone landings missing from the ledger

### QC-5444 read as round 1

- the 23: 2/23 at round>=2 · all 36/237 = 15.19%

| contrast | with | without | crude diff (pt) | MH diff (pt) | by fold (with vs without) |
|---|---|---|---|---|---|
| E3 | 3/75 = 4.0% | 3/118 = 2.5% | +1.5 | +0.9 | 2/22 vs 2/27 · 0/11 vs 0/25 · 1/42 vs 1/66 |
| E4 | 11/51 = 21.6% | 25/186 = 13.4% | +8.1 | +6.6 | 1/8 vs 6/50 · 10/17 vs 14/48 · 0/26 vs 5/88 |
| E5 | 30/174 = 17.2% | 6/63 = 9.5% | +7.7 | +10.7 | 4/32 vs 3/26 · 22/47 vs 2/18 · 4/95 vs 1/19 |
| E6 | 35/224 = 15.6% | 1/13 = 7.7% | +7.9 | +9.1 | 6/51 vs 1/7 · 24/62 vs 0/3 · 5/111 vs 0/3 |

### QC-5444 read as round 3

- the 23: 3/23 at round>=2 · all 37/237 = 15.61%

| contrast | with | without | crude diff (pt) | MH diff (pt) | by fold (with vs without) |
|---|---|---|---|---|---|
| E3 | 4/75 = 5.3% | 3/118 = 2.5% | +2.8 | +2.3 | 2/22 vs 2/27 · 0/11 vs 0/25 · 2/42 vs 1/66 |
| E4 | 11/51 = 21.6% | 26/186 = 14.0% | +7.6 | +6.0 | 1/8 vs 6/50 · 10/17 vs 14/48 · 0/26 vs 6/88 |
| E5 | 30/174 = 17.2% | 7/63 = 11.1% | +6.1 | +8.8 | 4/32 vs 3/26 · 22/47 vs 2/18 · 4/95 vs 2/19 |
| E6 | 36/224 = 16.1% | 1/13 = 7.7% | +8.4 | +9.3 | 6/51 vs 1/7 · 24/62 vs 0/3 · 6/111 vs 0/3 |

## Rows that did not land (secondary, shown only)

- 56 rows · with a readable commit: 0 · with a card found: 56
- of those with a card: cites rule/hand-over 16 · rework title 8
