"""Bench the dedup map stage: rows (with pipeline-clean vendor/category) grouped by a key, one request per
group, like the referee's route+map. Counts duplicate ids left after the referee's drop rule."""
import csv, json, re, sys, time, urllib.request, collections
prompt, key, runs = sys.argv[1], sys.argv[2], sys.argv[3:]
system = open(prompt).read().strip()
tot_kept = tot_dups = 0; secs = 0
for run in runs:
    g = {r["id"]: r for r in csv.DictReader(open(f"{run}/data/golden.csv"))}
    rows = [dict(r) for r in csv.DictReader(open(f"{run}/data/messy.csv")) if r["id"]]
    for r in rows: r["vendor"] = g[r["id"]]["vendor"]; r["category"] = g[r["id"]]["category"]
    groups = collections.defaultdict(list)
    for r in rows: groups[r[key]].append(r)
    counts = collections.Counter(r["id"] for r in rows)
    flagged = set()
    for k, b in groups.items():
        user = "Rows:\n" + json.dumps(b, ensure_ascii=False) + '\n\nReturn the corrected rows as a JSON array of objects with the same keys and every value as a string. A junk row or a duplicate that should be removed gets "drop": true.'
        body = {"model": "qwen2.5:3b", "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}], "stream": False, "options": {"temperature": 0.1, "num_predict": 120*len(b)+200}}
        t = time.time(); d = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"}))); secs += time.time() - t
        for m in re.findall(r"\{[^{}]*\}", d["message"]["content"]):
            try: o = json.loads(m)
            except Exception: continue
            if str(o.get("drop")).lower() in ("true", "1", "yes"): flagged.add((k, str(o.get("id"))))
    for rid, n in counts.items():
        if n > 1:
            tot_dups += 1
            # referee: a copy is dropped if flagged while another copy remains; all flagged -> keep one
            k = next(r[key] for r in rows if r["id"] == rid)
            if (k, rid) not in flagged: tot_kept += 1; print(f"  KEPT DUP {run.split('/')[-1]} {rid} bucket={k} size={len(groups[k])}")
print(f"{prompt} by {key}: {tot_dups - tot_kept}/{tot_dups} duplicate ids removed, {secs:.0f}s")
