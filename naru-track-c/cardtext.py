"""Card text for the track C annotation: which card a ledger row names, the card's own text,
and the institutional-citation patterns (e1, e2, e3).  Reads git only; writes nothing.
Reads no outcome column of the landing ledger."""
import re, subprocess, collections, functools

REPO = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
QUEUE_GLOB = 'village/workshop/queue/QC-*.md'

def git(*args):
    return subprocess.run(['git', '-C', REPO, *args], capture_output=True, text=True, errors='replace').stdout

@functools.lru_cache(maxsize=1)
def first_adds():
    """card id -> (commit, day, path) of the first time the card file entered git."""
    out = git('log', '--diff-filter=A', '--name-only', '--format=@%H %ad', '--date=short',
              '--since=2026-10-01', '--until=2026-12-09', '--', QUEUE_GLOB)
    first, cur = {}, None
    for ln in out.split('\n'):
        if ln.startswith('@'):
            cur = ln[1:].split()
        elif ln:
            m = re.search(r'(QC-\d+)\.md$', ln)
            if m:
                first[m.group(1)] = (cur[0], cur[1], ln)   # newest first: last write = earliest add
    return first

@functools.lru_cache(maxsize=None)
def raw_card(card):
    fa = first_adds().get(card)
    return git('show', f'{fa[0]}:{fa[2]}') if fa else None

# --- auto-attached text (Cody 1's list, 2026-12-13) ---------------------------------------
DROP_SECTIONS = re.compile(r'^##\s*(닮은 앞선 카드|자료 2\b|자료 3\b)')
QUEUE_LINE = re.compile(r'^\s*(-\s*\(대기 전\)|-\s*QC-\d+\s*·|\|\s*QC-\d+\s*\|)')

def own_lines(text):
    """The card's own lines: drops the attached sections, queue-list lines, check blocks and pin comments."""
    keep, drop, fence = [], False, False
    for ln in text.split('\n'):
        if ln.startswith('```'):
            fence = not fence
            continue
        if fence:
            continue
        if ln.startswith('## ') or ln.startswith('# '):
            drop = bool(DROP_SECTIONS.match(ln))
        if drop or QUEUE_LINE.match(ln) or ln.lstrip().startswith('<!-- pin:'):
            continue
        keep.append(ln)
    return keep

def norm(ln):
    return re.sub(r'\s+', ' ', ln.strip())

def template_lines(cards, min_cards=20, min_len=20):
    """Lines that recur word for word in at least min_cards cards: template text, not a citation."""
    c = collections.Counter()
    for k in cards:
        t = raw_card(k)
        if t:
            c.update({norm(l) for l in own_lines(t) if len(norm(l)) >= min_len})
    return {l for l, n in c.items() if n >= min_cards}

# --- the patterns (frozen in addendum 3 before any B card is read) -------------------------
E1 = re.compile(r'village/founder-report/provisional-rules\.md|village/decisions/|docs/standing-funnel\.md'
                r'|임시 규칙|규칙 대장|상시 규칙|STANDING|결정 [0-9]+호')
E2 = re.compile(r'village/desks/[^/\s`]+/[^\s`]+\.md|village/library/core/[^\s`]+\.md'
                r'|village/founder-report/[^\s`]*handoff[^\s`]*\.md|village/agora/[^\s`]+\.md'
                r'|village/registry/tribes/[^\s`]+\.md|village/tribes/[^/\s`]+/case-[^\s`]+\.md')
E3_TITLE = re.compile(r'QC-\d+\s*다시|\[다시 할 것\]\s*QC-\d+|\[착지 다시 맞추기\]\s*QC-\d+'
                      r'|QC-\d+의 착지 패치를 검토대로|QC-\d+\s*착지 등록 복구')
OTHER_CARD = re.compile(r'QC-\d+|LA-QC-\d+')

def annotate_card(card, templates):
    t = raw_card(card)
    if t is None:
        return None
    lines = [l for l in own_lines(t) if norm(l) not in templates]
    body = '\n'.join(lines)
    title = next((l for l in lines if l.startswith('# ')), '')
    others = {m for m in OTHER_CARD.findall(body) if m.replace('LA-', '') != card}
    return {'e1': bool(E1.search(body)), 'e2': bool(E2.search(body)),
            'e3': bool(E3_TITLE.search(title)), 'e3b': bool(others), 'title': title[:120]}
