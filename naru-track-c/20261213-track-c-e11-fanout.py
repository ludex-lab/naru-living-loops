import json,glob,re,collections,gzip
rows=[]
for f in sorted(glob.glob("village/provenance/ring-rows*.jsonl")):
    for l in open(f,encoding="utf-8"):
        if '"landing_recut"' in l:
            d=json.loads(l)
            if d.get("duty")=="landing_recut": rows.append(d)
seen={}
allc=[d for d in rows if d.get("outcome")=="conflict"]
for d in allc:
    seen.setdefault(d["card"],d)
def files(d):
    w=d.get("why","")
    return sorted(set(re.findall(r"(?:conflicts?: |; )([\w./-]+\.\w+) @@",w)))
print("landing_recut rows",len(rows),"conflict rows",len(allc),"distinct cards",len(seen))
print("first", min(d["ts"] for d in rows), "last", max(d["ts"] for d in rows))
c=collections.Counter(); nofile=0
for card,d in seen.items():
    fs=files(d)
    if not fs: nofile+=1
    for f in fs: c[f]+=1
print("cards without parsed file",nofile)
for f,n in c.most_common(8): print(n, f)
top=c.most_common(1)[0]
print("E11 share (cards touching top file / conflict cards):", top[1], "/", len(seen), "=", round(top[1]/len(seen)*100,1),"%")
# also per conflict row (not deduped)
c2=collections.Counter(f for d in allc for f in files(d))
t2=c2.most_common(1)[0]; print("per row:", t2, len(allc), round(t2[1]/len(allc)*100,1))
for card,d in sorted(seen.items(), key=lambda x:x[1]["ts"]): print(d["ts"][:16], card, d.get("creature"), files(d))
w=[d for d in allc if "2026-12-09T23"<=d["ring_start"]<"2026-12-10T02"]
print("two-ring check:", len(w), collections.Counter(f for d in w for f in files(d)).most_common(2))
# per ring-window distinct (card per ring) measure, full period
per=collections.Counter(); n=0
for d in {(d["ring_start"],d["card"]):d for d in allc}.values():
    n+=1
    for f in files(d): per[f]+=1
print("card-per-ring:", per.most_common(1), n)
