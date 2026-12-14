"""Track C join and analysis.  Written and committed before the annotation file is joined
to any outcome column.  Run once.  Usage: analyze.py annotation.tsv missing-annotation.tsv
missing-rounds.tsv auto-land-rows.tsv > result.md"""
import csv, sys, math
import numpy as np
import cardtext as ct

LEDGER = ct.REPO + '/village/provenance/landing-rounds.tsv'
FOLDS = (('2026-11-07', '2026-11-14'), ('2026-11-15', '2026-11-21'), ('2026-11-22', '2026-11-28'))
RIDGE = 1.0

def fold(day):
    return next(i for i, (a, b) in enumerate(FOLDS) if a <= day <= b)

def load(ann_path):
    ann = {r['line']: r for r in csv.DictReader(open(ann_path, encoding='utf-8'), delimiter='\t')}
    rows = []
    with open(LEDGER, encoding='utf-8') as fh:
        for i, ln in enumerate(fh, 1):
            if str(i) not in ann:
                continue
            p = ln.rstrip('\n').split('\t')
            r = dict(ann[str(i)]); assert r['commit'] == p[0] and r['day'] == p[1], f'line {i} moved'
            r.update(built_by=p[3], intervened=p[4], round=p[5], outcome=p[6])
            if r['outcome'] not in ('landed', 'returned', 'withdrawn'):
                sys.exit(f'line {i}: outcome {r["outcome"]!r} outside the closed set - stop')
            rows.append(r)
    assert len(rows) == len(ann)
    return rows

def rate(rows):
    n = len(rows); k = sum(r['y'] for r in rows)
    return k, n, (100 * k / n if n else float('nan'))

def contrast(rows, key, label):
    """Share at round>=2 with the flag against without it; crude difference and the Mantel-Haenszel
    risk difference over the three date folds (addendum 1)."""
    yes = [r for r in rows if key(r)]; no = [r for r in rows if not key(r)]
    k1, n1, p1 = rate(yes); k0, n0, p0 = rate(no)
    num = den = 0.0; per = []
    for f in range(3):
        a = [r for r in yes if r['fold'] == f]; b = [r for r in no if r['fold'] == f]
        if a and b:
            N = len(a) + len(b)
            num += (sum(r['y'] for r in a) * len(b) - sum(r['y'] for r in b) * len(a)) / N
            den += len(a) * len(b) / N
        per.append(f"{sum(r['y'] for r in a)}/{len(a)} vs {sum(r['y'] for r in b)}/{len(b)}")
    mh = 100 * num / den if den else float('nan')
    print(f'| {label} | {k1}/{n1} = {p1:.1f}% | {k0}/{n0} = {p0:.1f}% | {p1 - p0:+.1f} | {mh:+.1f} | {" · ".join(per)} |')

def fit(X, y):
    """Ridge logistic regression by Newton steps; the intercept is not penalised."""
    X = np.hstack([np.ones((len(X), 1)), X]); w = np.zeros(X.shape[1]); P = RIDGE * np.eye(X.shape[1]); P[0, 0] = 0
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ w)); g = X.T @ (p - y) + P @ w
        H = X.T @ (X * (p * (1 - p))[:, None]) + P + 1e-9 * np.eye(X.shape[1])
        step = np.linalg.solve(H, g); w -= step
        if np.abs(step).max() < 1e-8: break
    return w

def predict(w, X):
    return 1 / (1 + np.exp(-(np.hstack([np.ones((len(X), 1)), X]) @ w)))

def auc(y, p):
    pos = p[y == 1]; neg = p[y == 0]
    if not len(pos) or not len(neg): return float('nan')
    return float(((pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()) / (len(pos) * len(neg)))

def feats(r, with_e):
    v = [r['a'] == '2-4', r['a'] == '5+', r['b'] == '1', r['c'] == '1', r['d'] == '1']
    if with_e: v.append(r['e1'] == '1' or r['e2'] == '1')
    return [float(x) for x in v]

def crossfit(rows, with_e, label):
    y = np.array([r['y'] for r in rows], float); f = np.array([r['fold'] for r in rows])
    p = np.zeros(len(rows)); base = np.zeros(len(rows)); X = np.array([feats(r, with_e) for r in rows])
    per = []
    for k in range(3):
        tr, te = f != k, f == k
        p[te] = predict(fit(X[tr], y[tr]), X[te]); base[te] = y[tr].mean()
        bm, bb = ((p[te] - y[te]) ** 2).mean(), ((base[te] - y[te]) ** 2).mean()
        per.append((bb - bm, auc(y[te], p[te])))
    bm, bb = ((p - y) ** 2).mean(), ((base - y) ** 2).mean()
    print(f'| {label} | {len(rows)} | {bb:.4f} | {bm:.4f} | {bb - bm:+.4f} | {auc(y, p):.3f} | '
          + ' · '.join(f'{d:+.4f} (AUC {a:.2f})' for d, a in per) + f' | {sum(d > 0 for d, _ in per)}/3 |')
    return bm, bb, auc(y, p), per

def main(ann_path, miss_ann_path, miss_rounds_path, auto_path):
    rows = load(ann_path)
    print('# Track C - result of the single run\n')
    print(f'- ledger rows in segment B: {len(rows)} · outcomes: ' + ' · '.join(f"{o} {sum(r['outcome'] == o for r in rows)}" for o in ('landed', 'returned', 'withdrawn')))
    landed = [r for r in rows if r['outcome'] == 'landed']
    for r in landed:
        r['y'] = int(int(r['round']) >= 2); r['fold'] = fold(r['day'])
    prim = [r for r in landed if not r['built_by'].startswith('Cody')]
    k, n, p = rate(prim)
    print(f'- landed {len(landed)} · R5 removes {len(landed) - len(prim)} · primary sample {n} · round>=2: {k} ({p:.2f}%)')
    if (len(landed), n, k) != (220, 214, 34):
        sys.exit('the frozen counts 220 / 214 / 34 do not reproduce - stop')
    print('- by fold: ' + ' · '.join('{}/{}'.format(*rate([r for r in prim if r['fold'] == f])[:2]) for f in range(3)))
    print(f"- no landing commit readable (axes a-d empty): {sum(r['n_files'] == '' for r in prim)} · no card found (axes e empty): {sum(r['card_found'] == '0' for r in prim)}")
    print(f"- rows whose commit carries more than one ledger row: {sum(r['rows_on_commit'] not in ('', '1') for r in prim)}\n")

    ax = [r for r in prim if r['n_files'] != '']; cd = [r for r in prim if r['card_found'] == '1']
    cite = lambda r: r['e1'] == '1' or r['e2'] == '1'
    print('## Shares (E1, E2, E7)\n')
    print(f"- E1 cites a rule or a hand-over (e1 or e2): {sum(cite(r) for r in cd)}/{len(cd)} = {100 * sum(cite(r) for r in cd) / len(cd):.1f}%  (e1 {sum(r['e1'] == '1' for r in cd)} · e2 {sum(r['e2'] == '1' for r in cd)})")
    print(f"- E2 rework title (e3): {sum(r['e3'] == '1' for r in cd)}/{len(cd)} = {100 * sum(r['e3'] == '1' for r in cd) / len(cd):.1f}%  · names another card anywhere (e3b, count only): {sum(r['e3b'] == '1' for r in cd)}")
    print(f"- E7 pinned-file contact (c): {sum(r['c'] == '1' for r in ax)} of {len(ax)}")
    print(f"- a: 1 file {sum(r['a'] == '1' for r in ax)} · 2-4 {sum(r['a'] == '2-4' for r in ax)} · 5+ {sum(r['a'] == '5+' for r in ax)} · b {sum(r['b'] == '1' for r in ax)} · b wide {sum(r['b_wide'] == '1' for r in ax)} · d {sum(r['d'] == '1' for r in ax)}\n")

    hdr = '| contrast | with | without | crude diff (pt) | MH diff (pt) | by fold (with vs without) |\n|---|---|---|---|---|---|'
    print('## Contrasts on the primary sample (E3-E6)\n'); print(hdr)
    ne3 = [r for r in cd if r['e3'] != '1']
    contrast(ne3, cite, 'E3 cites rule/hand-over (e3 rows out)')
    contrast(ax, lambda r: r['b'] == '1', 'E4 shared-layer contact (b)')
    contrast(ax, lambda r: r['a'] == '5+', 'E5 five files or more (a)')
    contrast(ax, lambda r: r['d'] == '1', 'E6 tests in the patch (d)')
    print('\nSide rows (not thresholds):\n'); print(hdr)
    contrast(ax, lambda r: r['b_wide'] == '1', 'b wide (shared + village OS)')
    contrast(cd, lambda r: r['e3'] == '1', 'e3 rework title (definitional +1)')
    contrast(ne3, lambda r: r['e2'] == '1', 'e2 alone (e3 rows out)')
    single = [r for r in ax if r['rows_on_commit'] == '1']
    contrast(single, lambda r: r['b'] == '1', 'E4 on rows with a commit of their own')
    contrast(single, lambda r: r['a'] == '5+', 'E5 on rows with a commit of their own')

    print('\n## Item-level prediction (E9, E10) - leave one date fold out\n')
    print('| model | n | Brier base | Brier model | gain | AUC | per fold gain | folds better |\n|---|---|---|---|---|---|---|---|')
    m1 = crossfit(ax, False, 'a-d (all rows with a commit)')
    both = [r for r in ax if r['card_found'] == '1']
    m2 = crossfit(both, False, 'a-d (rows with a card)')
    m3 = crossfit(both, True, 'a-d + e (rows with a card)')
    t1 = (m1[1] - m1[0] >= 0.01) and (m1[2] >= 0.65) and sum(d > 0 for d, _ in m1[3]) >= 2
    t2 = (m2[0] - m3[0] >= 0.01) and sum((b[0] - a[0]) > 0 for a, b in zip(m2[3], m3[3])) >= 2
    print(f'\n- threshold 1 (demand profile predicts): gain {m1[1] - m1[0]:+.4f} (needs >= +0.0100), AUC {m1[2]:.3f} (needs >= 0.65) -> {"MET" if t1 else "not met"}')
    print(f'- threshold 2 (citation adds): extra gain {m2[0] - m3[0]:+.4f} (needs >= +0.0100), AUC change {m3[2] - m2[2]:+.3f} -> {"MET" if t2 else "not met"}')

    print('\n## Hand and ring-alone landings (addenda 1-2, Cody 1 12-13)\n')
    auto = {l.split('\t')[4][:9] for l in open(auto_path, encoding='utf-8') if l[:4] == '2026' and l.rstrip('\n').split('\t')[6] == 'yes'}
    ra = [r for r in prim if r['commit'][:9] in auto]
    print(f'- ring-alone landings recorded in the ledger: {len(ra)} · round 1: {sum(1 - r["y"] for r in ra)}')
    hand = [r for r in prim if r['commit'][:9] not in auto]; k, n, p = rate(hand)
    print(f'- hand landings only: {k}/{n} = {p:.1f}%')
    k, n, p = rate(landed); print(f'- with the six caretaker-built rows back in (220): {k}/{n} = {p:.2f}%')

    print('\n## Sensitivity pass (addendum 2): primary sample plus the 23 ring-alone landings missing from the ledger\n')
    ma = list(csv.DictReader(open(miss_ann_path, encoding='utf-8'), delimiter='\t'))
    rounds = [l.rstrip('\n').split('\t') for l in open(miss_rounds_path, encoding='utf-8')][1:]
    assert len(ma) == len(rounds) == 23 and all(a['commit'] == r[3] for a, r in zip(ma, rounds))
    for alt in (1, 3):
        ext = []
        for a, r in zip(ma, rounds):
            rd = int(r[4]) if r[1] != 'QC-5444' else alt
            ext.append(dict(a, y=int(rd >= 2), fold=fold(a['day'])))
        allr = prim + ext; k, n, p = rate(allr); k2, n2, _ = rate(ext)
        print(f'### QC-5444 read as round {alt}\n\n- the 23: {k2}/{n2} at round>=2 · all {k}/{n} = {p:.2f}%\n'); print(hdr)
        ax2 = [r for r in allr if r['n_files'] != '']; cd2 = [r for r in allr if r['card_found'] == '1' and r['e3'] != '1']
        contrast(cd2, cite, 'E3'); contrast(ax2, lambda r: r['b'] == '1', 'E4'); contrast(ax2, lambda r: r['a'] == '5+', 'E5'); contrast(ax2, lambda r: r['d'] == '1', 'E6'); print()

    print('## Rows that did not land (secondary, shown only)\n')
    nl = [r for r in rows if r['outcome'] != 'landed']
    print(f"- {len(nl)} rows · with a readable commit: {sum(r['n_files'] != '' for r in nl)} · with a card found: {sum(r['card_found'] == '1' for r in nl)}")
    nc = [r for r in nl if r['card_found'] == '1']
    if nc:
        print(f"- of those with a card: cites rule/hand-over {sum(cite(r) for r in nc)} · rework title {sum(r['e3'] == '1' for r in nc)}")

if __name__ == '__main__':
    main(*sys.argv[1:5])
