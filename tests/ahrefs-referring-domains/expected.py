"""Recomputes the expected result of ahrefs-referring-domains from input/referring-domains.csv.

Rules are the ones in skills/ahrefs-referring-domains/SKILL.md. Export date: the latest 'Last seen' date in the file
(the prompt gives no other date). Standard library only:  python tests/ahrefs-referring-domains/expected.py
"""
import csv
import datetime as dt
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda s: dt.date.fromisoformat(s)

with open(os.path.join(HERE, "input", "referring-domains.csv"), encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    for k in ("Domain rating", "Domain traffic", "Linked domains", "Links to target", "Dofollow links"):
        r[k] = int(r[k])
export = max(D(r["Last seen"]) for r in rows)
live = [r for r in rows if not r["Lost"]]
lost = [r for r in rows if r["Lost"]]
recent = [r for r in lost if (export - D(r["Lost"])).days <= 90]
old = [r for r in lost if (export - D(r["Lost"])).days > 90]


def flags(r):
    out = []
    if r["Linked domains"] >= 1000 and r["Domain traffic"] < 100:
        out.append(f"links out to {r['Linked domains']:,} domains with {r['Domain traffic']} traffic")
    if r["Links to target"] >= 100 and r["Domain traffic"] < 500:
        out.append(f"{r['Links to target']} links to you (sitewide) from a site with {r['Domain traffic']} traffic")
    return out


susp = [r for r in live if flags(r)]
clean = [r for r in live if not flags(r)]
tier = lambda r: "strong" if r["Domain rating"] >= 50 and r["Domain traffic"] >= 5000 else (
    "solid" if r["Domain rating"] >= 20 and r["Domain traffic"] >= 500 else "weak")
print(f"Export date (latest Last seen): {export}")
print(f"Live referring domains: {len(live)}; lost in the file: {len(lost)} ({len(recent)} in the last 90 days, {len(old)} older)")
dof = sum(1 for r in live if r["Dofollow links"] > 0)
print(f"Live with at least one dofollow link: {dof} of {len(live)} = {dof / len(live):.0%}")
print()
print("| Tier | Domains |")
print("|---|---|")
for t in ("strong", "solid", "weak"):
    ds = [r["Domain"] for r in clean if tier(r) == t]
    print(f"| {t} ({len(ds)}) | {', '.join(ds)} |")
print(f"| check by hand ({len(susp)}) | {', '.join(r['Domain'] for r in susp)} |")
print()
for r in susp:
    print(f"- {r['Domain']} (DR {r['Domain rating']}, first seen {r['First seen']}): {'; '.join(flags(r))}")
print()
print("| Recently lost | DR | Traffic | Dofollow links | Lost | Reclaim? |")
print("|---|---|---|---|---|---|")
for r in sorted(recent, key=lambda r: -r["Domain rating"]):
    rec = (r["Domain rating"] >= 30 or r["Domain traffic"] >= 1000) and r["Dofollow links"] > 0
    print(f"| {r['Domain']} | {r['Domain rating']} | {r['Domain traffic']:,} | {r['Dofollow links']} | {r['Lost']} | {'yes' if rec else 'no'} |")
print(f"Older losses left out: {', '.join(r['Domain'] + ' (' + r['Lost'] + ')' for r in old)}")
print()
months = []
y, m = export.year, export.month
for _ in range(12):
    months.append(f"{y:04d}-{m:02d}")
    m -= 1
    if m == 0:
        y, m = y - 1, 12
months.reverse()
counts = {mo: sum(1 for r in rows if r["First seen"][:7] == mo) for mo in months}
med = statistics.median(counts.values())
print("| Month | New referring domains |")
print("|---|---|")
for mo in months:
    spike = counts[mo] >= 3 * med and counts[mo] >= 5
    print(f"| {mo} | {counts[mo]}{' (spike)' if spike else ''} |")
print(f"Median per month: {med}; spike rule: >= 3 x median and >= 5")
sep = [r for r in rows if r["First seen"][:7] == "2026-09"]
print(f"2026-09 domains flagged for a hand check: {sum(1 for r in sep if flags(r))} of {len(sep)}")
