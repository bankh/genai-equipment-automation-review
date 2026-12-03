#!/usr/bin/env python3
"""Second-pass abstract backfill via OpenAlex for pool records that
Semantic Scholar could not fill. Rewrites pool_abstracts.csv in place
(source column of provenance: abstracts are only used for screening).

Usage: python3 scripts/fetch_abstracts_openalex.py v2
"""
import csv, json, sys, time, urllib.parse, urllib.request
from pathlib import Path

VER = sys.argv[1] if len(sys.argv) > 1 else "v2"
ROOT = Path(__file__).resolve().parents[1]
F = ROOT / ("data/pool_" + VER) / "pool_abstracts.csv"

def deinvert(inv):
    pos = {}
    for word, idxs in inv.items():
        for i in idxs:
            pos[i] = word
    return " ".join(pos[i] for i in sorted(pos))

rows = list(csv.DictReader(open(F, newline='', encoding='utf-8')))
need = [r["doi"] for r in rows if r["doi"] and not r["abstract"].strip()]
print(f"{len(need)} DOIs missing abstracts; querying OpenAlex")

got = {}
BATCH = 50
for i in range(0, len(need), BATCH):
    chunk = need[i:i + BATCH]
    flt = "doi:" + "|".join(chunk)
    url = ("https://api.openalex.org/works?filter=" + urllib.parse.quote(flt)
           + "&per-page=50&select=doi,abstract_inverted_index"
           + "&mailto=your-email@example.edu")
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(
                    url, headers={"User-Agent": "prisma-slr-review"}), timeout=60) as resp:
                data = json.loads(resp.read())
            break
        except Exception as e:
            time.sleep(3 * (attempt + 1))
    else:
        print(f"  batch {i//BATCH}: FAILED, skipping"); continue
    n = 0
    for w in data.get("results", []):
        d = (w.get("doi") or "").replace("https://doi.org/", "").lower()
        inv = w.get("abstract_inverted_index")
        if d and inv:
            got[d] = deinvert(inv); n += 1
    if (i // BATCH) % 10 == 0 or i + BATCH >= len(need):
        print(f"  batch {i//BATCH + 1}/{(len(need)-1)//BATCH + 1}: cumulative {len(got)}")
    time.sleep(0.15)

for r in rows:
    if not r["abstract"].strip() and r["doi"] in got:
        r["abstract"] = got[r["doi"]]

hdr = ["title", "doi", "authors", "year", "source", "doc_type", "dbs", "abstract"]
with open(F, "w", newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(hdr)
    for r in rows:
        w.writerow([r[h] for h in hdr])

n = sum(1 for r in rows if r["abstract"].strip())
print(f"\nOpenAlex added {len(got)}; total {n}/{len(rows)} with abstracts ({n/len(rows):.0%})")
