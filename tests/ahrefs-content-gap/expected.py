"""Recomputes the expected result of ahrefs-content-gap from input/content-gap.csv.

Rules are the ones in skills/ahrefs-content-gap/SKILL.md (defaults: minimum volume 50, reachable KD 30).
Standard library only:  python tests/ahrefs-content-gap/expected.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OWN = "brewcraft.example"
MIN_VOLUME = 50
REACHABLE_KD = 30


def pos(v):
    v = (v or "").strip()
    return int(float(v)) if v else None


def norm(k):
    return " ".join(w[:-1] if w.endswith("s") and len(w) > 3 else w for w in k.lower().split())


with open(os.path.join(HERE, "input", "content-gap.csv"), encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
competitors = [c for c in rows[0].keys() if c.endswith(".example") and c != OWN]
brands = [c.split(".")[0] for c in competitors]

kept, dropped = [], []
for r in rows:
    k = r["Keyword"]
    vol, kd = int(r["Volume"]), int(r["KD"])
    own = pos(r[OWN])
    inter = sum(1 for c in competitors if pos(r[c]) is not None and pos(r[c]) <= 10)
    if own is not None and own <= 10:
        dropped.append((k, vol, f"you already rank {own}"))
        continue
    if any(b in k.lower() for b in brands):
        dropped.append((k, vol, "competitor brand"))
        continue
    if "local" in r["Intents"].lower() or "near me" in k.lower():
        dropped.append((k, vol, "local intent"))
        continue
    if vol < MIN_VOLUME:
        dropped.append((k, vol, f"volume below {MIN_VOLUME}"))
        continue
    if inter == 0:
        dropped.append((k, vol, "no competitor in the top 10"))
        continue
    kept.append(dict(k=k, vol=vol, kd=kd, own=own, inter=inter, parent=r["Parent topic"], intent=r["Intents"]))

clusters = {}
for r in kept:
    clusters.setdefault(r["parent"], []).append(r)

out = []
for parent, ks in clusters.items():
    seen, distinct, variants = {}, [], []
    for r in sorted(ks, key=lambda x: -x["vol"]):
        n = norm(r["k"])
        if n in seen:
            variants.append((r["k"], seen[n]))
            continue
        seen[n] = r["k"]
        distinct.append(r)
    head = max(distinct, key=lambda x: x["vol"])
    vol = sum(r["vol"] for r in distinct)
    if head["inter"] >= 2 and head["kd"] <= REACHABLE_KD:
        tier = "A"
    elif (head["inter"] >= 2 and head["kd"] <= 50) or (head["inter"] == 1 and head["kd"] <= REACHABLE_KD):
        tier = "B"
    else:
        tier = "C"
    improve = any(r["own"] is not None and 11 <= r["own"] <= 20 for r in distinct)
    action = "improve the page that ranks " + "/".join(str(r["own"]) for r in distinct if r["own"] and r["own"] <= 20) if improve else "new page"
    out.append(dict(parent=parent, n=len(distinct), vol=vol, kd=head["kd"], inter=head["inter"], tier=tier,
                    action=action, improve=improve, intent=head["intent"], variants=variants))

out.sort(key=lambda c: (c["tier"], not (c["tier"] == "A" and c["improve"]), -c["vol"]))
print("| Tier | Parent topic | Keywords | Volume (sum) | Head KD | Competitors in top 10 (head) | Intent | Action |")
print("|---|---|---|---|---|---|---|---|")
for c in out:
    print(f"| {c['tier']} | {c['parent']} | {c['n']} | {c['vol']:,} | {c['kd']} | {c['inter']} | {c['intent']} | {c['action']} |")
print()
for c in out:
    for v, kept_as in c["variants"]:
        print(f"- close variant counted once: '{v}' (kept '{kept_as}')")
print()
print("| Dropped keyword | Volume | Reason |")
print("|---|---|---|")
for k, v, why in dropped:
    print(f"| {k} | {v:,} | {why} |")
