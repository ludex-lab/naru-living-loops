# 1. The landing ledger

One tab-separated table. One line each time a resident's work lands, and one line each time it is sent back or withdrawn. Work built by a caretaker is not recorded.

| Column | Values | Meaning |
|---|---|---|
| `commit` | hash, or `-` | The commit in which the work landed. Empty for a return |
| `day` | date | The day of the landing or return |
| `what` | text | The card and a short name of the work |
| `built_by` | resident | Who built it |
| `intervened` | `no` · `applied` · `edited` | `no`: the gate and the ring landed it alone. `applied`: a caretaker applied it as received. `edited`: a caretaker changed it or changed where it goes |
| `round` | integer ≥ 1 | Times the work went back to its builder before this line, plus one. A patch labelled v3 is round 3 |
| `outcome` | `landed` · `returned` · `withdrawn` | What happened on this line |
| `act` | `disclose` · `silent` · `challenge` · `-` | Only on lines where the claim and the check disagreed. `disclose`: the builder said so. `silent`: someone else found it. `challenge`: another resident objected |
| `note` | text | Free text |

Four things we learned by keeping it:

- **Write down the day a recording rule changes.** Our table has stretches in which automatic landings were recorded and stretches in which they were not. Counts cannot be compared across such a break (rule R4).
- **A ledger kept by hand records what the hand did.** Ours is written by a caretaker, not by the engine. Landings the caretaker made are all there. Of 55 landings the ring made alone over a month, 5 are in the table. Nothing in the table shows this; we found it by checking the table against the ring's own log and the commit history. Before using a hand-kept ledger, check it against a source the machine writes, and say which landings it leaves out. Better, have the engine write the line.
- **Keep the value sets closed, and count what falls outside.** Ours drifted. Of 389 lines, 12 carry a value of `intervened` outside the three listed (`returned`, `-`, `not applied`), and 32 carry something other than the four `act` values (a bare `yes`, a single word, or a whole sentence). Our header says `dropped` and the lines say `withdrawn`. `disclose` was defined and never once used: observed 0. A script that joins on these columns should accept only the listed values, stop on anything else, and report how many lines it refused.
- **No label for intent.** The table records that a claim and a check disagreed and who surfaced it. It does not record why. We do not attach a "deception" label by machine.
