"""Recomputes the expected result of ahrefs-top-pages-decay from input/.

Rules are the ones in skills/ahrefs-top-pages-decay/SKILL.md (defaults: minimum previous traffic 100,
decaying at -30% and a loss of at least 100, watch at -15% or worse outside the decay rule).
Standard library only:  python tests/ahrefs-top-pages-decay/expected.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, "input", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


tp = load("top-pages-compare.csv")
gsc = {r["Page"]: r for r in load("gsc-pages-compare.csv")}
for r in tp:
    for k in ("Current traffic", "Previous traffic", "Current keywords", "Previous keywords",
              "Current top keyword position", "Previous top keyword position"):
        r[k] = int(r[k])

out, small = [], []
for r in tp:
    prev, cur = r["Previous traffic"], r["Current traffic"]
    if prev < 100:
        small.append(r["URL"])
        continue
    ch = cur / prev - 1
    loss = prev - cur
    if 100 * loss >= 30 * prev and loss >= 100:
        status = "decaying"
    elif 100 * loss >= 15 * prev:
        status = "watch"
    else:
        status = "stable or growing"
    pattern = "-"
    if status != "stable or growing":
        twins = [o["URL"] for o in tp if o is not r and o["Top keyword"] == r["Top keyword"]]
        dpos = r["Current top keyword position"] - r["Previous top keyword position"]
        prior_keywords = r["Previous keywords"]
        kch = r["Current keywords"] / prior_keywords - 1 if prior_keywords else None
        g = gsc.get(r["URL"])
        prior_impressions = int(g["Previous Impressions"]) if g else 0
        ich = int(g["Current Impressions"]) / prior_impressions - 1 if prior_impressions else None
        if twins:
            pattern = "two pages for one keyword (consolidate with " + ", ".join(t.split(".example")[1] for t in twins) + ")"
        elif dpos >= 3:
            pattern = f"ranking loss (top keyword {r['Previous top keyword position']} to {r['Current top keyword position']})"
        elif abs(dpos) <= 2 and kch is not None and kch <= -0.30:
            pattern = f"lost long tail (keywords {kch:+.0%}, top position within 2)"
        elif abs(dpos) <= 2 and kch is not None and ich is not None and ich <= -0.20:
            pattern = f"less demand (GSC impressions {ich:+.0%})"
        elif abs(dpos) <= 2 and kch is not None and ich is not None:
            if int(g["Previous Clicks"]) <= 0 or int(g["Current Clicks"]) * 100 > 90 * int(g["Previous Clicks"]):
                pattern = "no clear pattern"
            else:
                pattern = f"fewer clicks at the same rank (GSC impressions {ich:+.0%})"
        else:
            pattern = "no clear pattern"
    g = gsc.get(r["URL"])
    if g and int(g["Previous Clicks"]) > 0:
        previous_clicks, current_clicks = int(g["Previous Clicks"]), int(g["Current Clicks"])
        gch = current_clicks / previous_clicks - 1
        conf = "confirmed" if current_clicks * 100 <= previous_clicks * 80 else ("partly" if current_clicks * 100 <= previous_clicks * 90 else "not confirmed")
        gtxt = f"{previous_clicks:,} to {current_clicks:,} ({gch:+.0%})"
    else:
        conf, gtxt = "Ahrefs estimate only", "-"
    if status != "stable or growing" and conf == "not confirmed":
        pattern = "Ahrefs estimate only: real clicks did not fall; no action"
    out.append(dict(url=r["URL"].split(".example")[1], prev=prev, cur=cur, ch=ch, loss=loss, status=status,
                    pattern=pattern, gsc=gtxt, conf=conf if status != "stable or growing" else "-",
                    gloss=(int(g["Previous Clicks"]) - int(g["Current Clicks"])) if g else 0))

order = {"decaying": 0, "watch": 1, "stable or growing": 2}
cr = {"confirmed": 0, "partly": 1, "Ahrefs estimate only": 2, "not confirmed": 3, "-": 4}
out.sort(key=lambda o: (order[o["status"]], cr[o["conf"]], -o["loss"]))
print("| Status | Page | Ahrefs traffic, previous to current | Change | GSC clicks, previous to current | Real clicks | Pattern |")
print("|---|---|---|---|---|---|---|")
for o in out:
    print(f"| {o['status']} | {o['url']} | {o['prev']:,} to {o['cur']:,} | {o['ch']:+.0%} | {o['gsc']} | {o['conf']} | {o['pattern']} |")
print()
dec = [o for o in out if o["status"] == "decaying"]
print(f"Decaying: {len(dec)} pages, Ahrefs estimated loss {sum(o['loss'] for o in dec):,} visits a month; "
      f"confirmed by GSC: {sum(1 for o in dec if o['conf'] == 'confirmed')}, "
      f"real clicks lost on those: {sum(o['gloss'] for o in dec if o['conf'] == 'confirmed'):,} per 28 days")
print(f"Not checked (previous traffic < 100): {', '.join(u.split('.example')[1] for u in small)}")
