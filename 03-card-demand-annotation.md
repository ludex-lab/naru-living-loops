# 3. Annotating what a card demands

Each unit of work gets six annotations. **They are attached before its outcome is read.** The annotation script reads only the columns `commit`, `day` and `what`. The file of annotations is frozen (hashed) and only then joined to `round` and `outcome`.

| Axis | Values | Read from | How |
|---|---|---|---|
| a. Size | 1 file · 2–4 · 5 or more | Files changed in the landing commit | Mechanical |
| b. Shared-layer contact | yes · no | Whether a changed path is on the village's list of shared paths | Mechanical. The list is fixed before outcomes are read |
| c. Pinned-file contact | yes · no | Whether a changed file is pinned by a running experiment or a fixed end-of-ring command | Mechanical |
| d. Tests travel with the patch | yes · no | Whether the patch adds or changes a test file | Mechanical |
| e1. Cites a rule | yes · no | The card text points to an entry in a rule ledger or standing rule | Pattern |
| e2. Cites a hand-over | yes · no | The card text points to a hand-over note or desk document by path | Pattern |
| e3. Cites an earlier verdict | yes · no | The card text names an earlier card or an earlier audit verdict | Pattern |
| f. Subtasks needed | numbers from the subtask list | The card's steps and its "done" line | By hand; used in the role-rotation study |

Three cautions:

- **Tune patterns outside the stretch you will count.** We tuned the patterns for e1–e3 on cards from the stretches before and after the counted one.
- **Leave e3 out of the comparison.** Under rule R2, a card that names an earlier card is by definition one round later. Including it makes "cards that cite the institution go back more often" come out of the counting rule itself. Report how many units carry e3, and compare e1-or-e2 against none.
- **Annotate what failed only where the patch can be found.** For returned or withdrawn work the patch is often missing. Whether the axes can be read is then tangled with the outcome. Keep those units in a separate table and say how many could not be annotated.
