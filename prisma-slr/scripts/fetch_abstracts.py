#!/usr/bin/env python3
"""Backfill abstracts for the deduplicated pool via the Semantic Scholar
Graph batch API (free, DOI-keyed, 500 ids/call). Records without a DOI or
without an S2 abstract keep an empty field (title-only screening for those).

Usage: python3 scripts/fetch_abstracts.py v2   (from pipeline root)
Out:   data/pool_<VER>/pool_abstracts.csv  (pool.csv + abstract column)
"""
import csv, json, sys, time, urllib.request
from pathlib import Path

VER = sys.argv[1] if len(sys.argv) > 1 else "v2"
ROOT = Path(__file__).resolve().parents[1]
POOL = ROOT / ("data/pool_" + VER) / "pool.csv"
OUT = ROOT / ("data/pool_" + VER) / "pool_abstracts.csv"
API = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract,externalIds"

rows = list(csv.DictReader(open(POOL, newline='', encoding='utf-8')))
dois = [r["doi"] for r in rows if r["doi"]]
print(f"{len(rows)} pool records, {len(dois)} with DOI")

abstracts = {}
BATCH = 500
for i in range(0, len(dois), BATCH):
    chunk = dois[i:i + BATCH]
    body = json.dumps({"ids": [f"DOI:{d}" for d in chunk]}).encode()
    for attempt in range(6):
        try:
            req = urllib.request.Request(API, data=body,
                headers={"Content-Type": "application/json",
                         "User-Agent": "prisma-slr-review (mailto:your-email@example.edu)"})
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read())
            break
        except Exception as e:
            wait = 5 * (attempt + 1)
            print(f"  batch {i//BATCH}: {e} — retry in {wait}s")
            time.sleep(wait)
    else:
        print(f"  batch {i//BATCH}: FAILED after retries, skipping")
        data = []
    got = 0
    for doi, rec in zip(chunk, data):
        if rec and rec.get("abstract"):
            abstracts[doi] = rec["abstract"]
            got += 1
    print(f"  batch {i//BATCH + 1}/{(len(dois)-1)//BATCH + 1}: {got}/{len(chunk)} abstracts")
    time.sleep(3)  # unauthenticated rate limit

with open(OUT, "w", newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(["title", "doi", "authors", "year", "source", "doc_type", "dbs", "abstract"])
    for r in rows:
        w.writerow([r["title"], r["doi"], r["authors"], r["year"], r["source"],
                    r["doc_type"], r["dbs"], abstracts.get(r["doi"], "")])

n = sum(1 for r in rows if r["doi"] in abstracts)
print(f"\nWrote {OUT.name}: {n}/{len(rows)} records with abstracts ({n/len(rows):.0%})")
