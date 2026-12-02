"""Score one column-locked vote stage like the referee would. Usage: bench2.py prompt.md column batch run_dir [n]
Merges replies by id exactly as the referee's vote does (only the column is taken). Prints accuracy vs the
archived golden of that run (dev evaluation only) and seconds / output tokens."""
import csv, json, re, sys, time, urllib.request
prompt, column, batch, run = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].rstrip("/")
n = int(sys.argv[5]) if len(sys.argv) > 5 else 999
rd = lambda f: list(csv.DictReader(open(f"{run}/data/{f}")))
golden = {r["id"]: r for r in rd("golden.csv")}
rows = [r for r in rd("messy.csv") if r["id"]][:n]
system = open(prompt).read().strip()
ok = bad = changed_wrong = 0; secs = toks = 0
for i in range(0, len(rows), batch):
    b = rows[i:i+batch]
    user = "Rows:\n" + json.dumps(b, ensure_ascii=False) + f'\n\nReturn the corrected rows as a JSON array of objects with the same keys and every value as a string, changing only "{column}".'
    body = {"model": "qwen2.5:3b", "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}], "stream": False, "options": {"temperature": 0.1, "num_predict": 120*len(b)+200}}
    t = time.time(); d = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})))
    secs += time.time() - t; toks += d.get("eval_count", 0)
    txt = d["message"]["content"]; ans = {}
    for m in re.findall(r"\{[^{}]*\}", txt):
        try: o = json.loads(m)
        except Exception: continue
        if isinstance(o, dict) and str(o.get("id","")).strip(): ans.setdefault(str(o["id"]).strip(), o)
    for r in b:
        got = str(ans.get(r["id"], {}).get(column, r[column])); want = golden[r["id"]][column]
        if got == want: ok += 1
        else:
            bad += 1; print(f"  MISS {r['id']} in={r[column]!r} got={got!r} want={want!r}")
print(f"{prompt} {column} batch={batch}: {ok}/{ok+bad} right, {secs:.0f}s, {toks/len(rows):.0f} tok/row")
