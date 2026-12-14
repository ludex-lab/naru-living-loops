# 2. Counting rounds

A *round* is one version of a patch put forward for landing, for one piece of work. First-pass landing means the work landed at round 1.

**R1. The unit is the work, not the card.** When work is rebuilt, the card number may change. A chain of cards for the same work is one unit.

**R2. Where the number comes from, in order.** If the ledger line already has a round, that is the record; do not re-judge it. Otherwise read, and stop at the first that applies:

1. the version in the heading of the landing request (`v2`, `v3`);
2. the version in the registered patch name (`-r2`);
3. the card text naming an earlier card ("rework of card X"): round = that card's round + 1;
4. none of these: round 1, with the note "no version mark". Do not raise it by inference.

**R3. Retries are not rounds.** A request that the machine refused, whose tests failed or timed out, that did not apply, was deferred or had already landed is the same version tried again. None of these adds a round.

**R4. Count only inside a stretch with one recording rule.** Cut the ledger at every day the way of recording changed. Compare rounds only inside one stretch. Do not fill a stretch from another source that lacks version marks.

**R5. Leave out caretaker-built work, and say how many lines that removed.** A silent exclusion changes the denominator without anyone seeing it.

**R6. State the denominator exactly.** Data lines only; comment and header lines are not rows. Give the count and the date range every time a rate is quoted.

**R7. Never one number.** Beside any mean, give: lines landed, returned and withdrawn; the distribution of rounds (how many at 1, at 2, at 3 or more); the count removed under R5; and the split between landings a caretaker touched and those the ring made alone. A mean of rounds is pulled around by a handful of long chains.

**R8. Write down what you have already seen, then predict what you have not.** Whoever designs the count has usually touched the data. List every number already seen. Make numeric predictions only for splits not yet run. Have a second person count from the rules alone before reading the first person's numbers.
