import json, sys
import lib2
DROP=set(); FIXT={}
def words_in(cap, a, b):
    d = json.load(open(f"{cap}.json"))
    ws = [w for s in d for w in s["w"] if w[0] >= a - 0.05 and w[1] <= b + 0.3]
    ws = [w for w in ws if str(w[0]) not in DROP]
    for w in ws:
        if str(w[0]) in FIXT: w[2] = FIXT[str(w[0])]
    s0 = ws[0][0]
    return s0, ws[-1][1], [[round(w[0]-s0,2), round(w[1]-s0,2), w[2]] for w in ws]
CUTS = json.load(open("cuts.json"))
out = {}
for c in CUTS:
    if len(sys.argv) > 1 and c["id"] not in sys.argv[1:]: continue
    DROP.clear(); DROP.update(c.get("drop", [])); FIXT.clear(); FIXT.update(c.get("fixt", {}))
    s0, e0, ws = words_in(c["cap"], c["a"], c["b"])
    txt = lib2.build(c["id"], ws, c["label"], c["hook"], c["cta"], "out", fix=c.get("fix"))
    out[c["id"]] = {"cap": c["cap"], "start": round(s0 - 0.3, 2), "dur": round(e0 - s0 + 0.6, 2), "text": txt, "clip_guess": c.get("clip_guess")}
    print(c["id"], out[c["id"]]["start"], out[c["id"]]["dur"]); print(txt); print()
old = json.load(open("render.json")) if __import__("os").path.exists("render.json") else {}
old.update(out); json.dump(old, open("render.json", "w"), ensure_ascii=False, indent=1)
