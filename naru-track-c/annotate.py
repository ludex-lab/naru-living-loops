"""Track C annotation.  Reads ONLY the columns commit, day, what of the landing ledger
(and day, card, commit of the list of ring-alone landings missing from it), then git.
Writes the demand axes a-d and the citation axes e1-e3 per row.  Never reads round,
outcome, act, intervened, built_by or note."""
import csv, re, sys, collections
import cardtext as ct

LEDGER = ct.REPO + '/village/provenance/landing-rounds.tsv'
B_FROM, B_TO = '2026-11-07', '2026-11-28'

SHARED_A = ('ludex/blocks/', 'ludex/core/', 'ludex/cadence/', 'ludex/cli.py', 'ludex/__main__.py',
            'ludex/portable_fcntl.py', 'ludex/village/hub_outbox.py')
SHARED_A_RX = re.compile(r'^tools/hub_[^/]*\.py$')
SHARED_B = ('ludex/village/', 'ludex/tribe_know/', 'ludex/shared_facts/', 'ludex/skills/',
            'ludex/working_know', 'ludex/know_release.py')
PINS_ALWAYS = {'ludex/blocks/adapters/codex_cli.py', 'ludex/core/carriage.py',
               'research/village-founding/experiment_run.py',
               'village/desks/registry/registry_events_ring.py', 'village/desks/registry/organ_ring_diff.py'}
PINS_FROM = {'ludex/village/input_required.py': '2026-11-25', 'ludex/village/approvals_shadow.py': '2026-11-25'}

def changed(commit):
    out = ct.git('show', '--no-renames', '--format=', '--name-only', commit)
    return [l for l in out.split('\n') if l.strip()]

def axes(commit, day):
    f = changed(commit) if commit and commit != '-' else []
    if not f:
        return dict(n_files='', a='', b='', b_wide='', c='', d='')
    is_a = lambda p: p.startswith(SHARED_A) or bool(SHARED_A_RX.match(p))
    return dict(n_files=len(f), a='1' if len(f) == 1 else ('2-4' if len(f) <= 4 else '5+'),
                b=int(any(is_a(p) for p in f)),
                b_wide=int(any(is_a(p) or p.startswith(SHARED_B) for p in f)),
                c=int(any(p in PINS_ALWAYS or (p in PINS_FROM and day >= PINS_FROM[p]) for p in f)),
                d=int(any(p.startswith('tests/') for p in f)))

def cite(card, templates):
    r = ct.annotate_card(card, templates) if card else None
    if r is None:
        return dict(card_found=0, e1='', e2='', e3='', e3b='')
    return dict(card_found=1, e1=int(r['e1']), e2=int(r['e2']), e3=int(r['e3']), e3b=int(r['e3b']))

def main(out_ledger, out_missing, missing_tsv):
    templates = ct.template_lines(list(ct.first_adds()))
    rows = []
    with open(LEDGER, encoding='utf-8') as fh:
        for i, ln in enumerate(fh, 1):
            if ln.startswith('#') or ln.startswith('commit\t'):
                continue
            commit, day, what = ln.rstrip('\n').split('\t')[:3]      # the only three columns read
            if B_FROM <= day <= B_TO:
                cards = re.findall(r'QC-\d+', what)
                rows.append(dict(line=i, commit=commit, day=day, card=cards[0] if cards else '', n_cards_named=len(cards)))
    share = collections.Counter(r['commit'] for r in rows if r['commit'] != '-')
    cols = ['line', 'commit', 'day', 'card', 'n_cards_named', 'rows_on_commit', 'n_files', 'a', 'b', 'b_wide', 'c', 'd',
            'card_found', 'e1', 'e2', 'e3', 'e3b']
    with open(out_ledger, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, cols, delimiter='\t'); w.writeheader()
        for r in rows:
            r.update(rows_on_commit=share.get(r['commit'], ''), **axes(r['commit'], r['day']), **cite(r['card'], templates))
            w.writerow(r)
    with open(missing_tsv, encoding='utf-8') as fh, open(out_missing, 'w', newline='', encoding='utf-8') as out:
        w = csv.DictWriter(out, cols, delimiter='\t'); w.writeheader()
        for i, ln in enumerate(fh, 1):
            if i == 1:
                continue
            day, card, _built, commit = ln.rstrip('\n').split('\t')[:4]   # round, basis, note are not read
            r = dict(line=f'm{i-1}', commit=commit, day=day, card=card, n_cards_named=1, rows_on_commit=1)
            r.update(**axes(commit, day), **cite(card, templates)); w.writerow(r)
    print('ledger rows in B:', len(rows), '· template lines:', len(templates))

if __name__ == '__main__':
    main(*sys.argv[1:4])
