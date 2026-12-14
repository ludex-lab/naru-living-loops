"""Base rates of the e patterns on segments A (11-04~06) and C (11-29~12-06) only."""
import collections, re, sys
import cardtext as ct
fa = ct.first_adds()
A = [k for k, v in fa.items() if '2026-11-04' <= v[1] <= '2026-11-06']
C = [k for k, v in fa.items() if '2026-11-29' <= v[1] <= '2026-12-06']
T = ct.template_lines(A + C)
print('cards A', len(A), 'C', len(C), 'template lines', len(T))
for name, S in (('A', A), ('C', C)):
    r = [ct.annotate_card(k, T) for k in S]
    r = [x for x in r if x]
    n = len(r)
    print(name, n, {k: f"{sum(x[k] for x in r)} ({100*sum(x[k] for x in r)/n:.1f}%)" for k in ('e1', 'e2', 'e3', 'e3b')},
          'e1|e2 not e3:', sum((x['e1'] or x['e2']) and not x['e3'] for x in r))
if '-v' in sys.argv:
    hits = collections.Counter()
    for k in A + C:
        t = ct.raw_card(k)
        for l in ct.own_lines(t):
            if ct.norm(l) in T: continue
            for nm, rx in (('e1', ct.E1), ('e2', ct.E2)):
                for m in rx.findall(l):
                    hits[(nm, re.sub(r'\d+', 'N', m)[:70])] += 1
    for (nm, m), c in hits.most_common(40): print(f'{c:5d} {nm} {m}')
    tl = [l for l in T if ct.E1.search(l) or ct.E2.search(l)]
    print('template lines that would have matched:', len(tl))
    for l in tl[:8]: print('   T:', l[:150])
