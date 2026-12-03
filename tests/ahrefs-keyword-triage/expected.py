"""Recomputes the expected result of ahrefs-keyword-triage from input/keywords-explorer.csv.

Rules are the ones in skills/ahrefs-keyword-triage/SKILL.md (defaults: reachable KD 30, minimum traffic potential 200,
competitor brand 'grindhouse' named by the user in tests/ahrefs-keyword-triage/prompt.md).
Standard library only:  python tests/ahrefs-keyword-triage/expected.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REACHABLE_KD = 30
MIN_TP = 200
COMPETITOR_BRANDS = ["grindhouse"]

with open(os.path.join(HERE, "input", "keywords-explorer.csv"), encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
by_kw = {r["Keyword"]: r for r in rows}

topics = {}
for r in rows:
    topics.setdefault(r["Parent Keyword"] or r["Keyword"], []).append(r)

res = []
for parent, ks in topics.items():
    prow = by_kw.get(parent)
    src = prow if prow else max(ks, key=lambda x: int(x["Volume"]))
    kd = int(src["Difficulty"])
    tp = int(src["Traffic potential"]) if prow else max(int(x["Traffic potential"]) for x in ks)
    vol = sum(int(x["Volume"]) for x in ks)
    nav = "navigational" in src["Intents"].lower()
    aio = any("ai overview" in x["SERP features"].lower() for x in ks)
    if nav and any(b in parent for b in COMPETITOR_BRANDS):
        verdict, why = "drop", "competitor brand, navigational"
    elif tp < MIN_TP:
        verdict, why = "drop", f"traffic potential {tp} < {MIN_TP}"
    elif kd <= REACHABLE_KD:
        verdict, why = "target now", f"KD {kd} <= {REACHABLE_KD}"
    elif kd <= REACHABLE_KD + 30:
        verdict, why = "build up", f"KD {kd} in {REACHABLE_KD + 1}-{REACHABLE_KD + 30}"
    else:
        verdict, why = "later", f"KD {kd} > {REACHABLE_KD + 30}"
    res.append(dict(parent=parent, in_list=bool(prow), n=len(ks), vol=vol, tp=tp, kd=kd, verdict=verdict, why=why,
                    aio=aio, intent=src["Intents"], members=[x["Keyword"] for x in ks if x["Keyword"] != parent]))

order = {"target now": 0, "build up": 1, "later": 2, "drop": 3}
res.sort(key=lambda t: (order[t["verdict"]], -t["tp"]))
print("| Verdict | Topic (parent keyword) | Parent row in file | Keywords | Volume (sum) | Traffic potential | KD | Intent | AI Overview | Folded in |")
print("|---|---|---|---|---|---|---|---|---|---|")
for t in res:
    print(f"| {t['verdict']} | {t['parent']} | {'yes' if t['in_list'] else 'no'} | {t['n']} | {t['vol']:,} | {t['tp']:,} | {t['kd']} | {t['intent']} | "
          f"{'yes' if t['aio'] else 'no'} | {', '.join(t['members']) or '-'} |")
