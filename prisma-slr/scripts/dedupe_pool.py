#!/usr/bin/env python3
"""Pool the per-database pulls into one deduplicated record set (PRISMA:
records after duplicates removed), preserving provenance.

Merge rules: DOI exact (case-insensitive, normalized) first, then fuzzy
title match (>=0.92 similarity on normalized titles AND same year +-1) to
catch DOI-less duplicates. Conservative on purpose: false merges corrupt
counts, false non-merges only inflate screening work.

Usage: python3 scripts/dedupe_pool.py  (from pipeline root)
Out:   data/pool_v0/pool.csv, pool_report.json
"""
import csv, json, re, difflib, sys
from pathlib import Path
VER = sys.argv[1] if len(sys.argv) > 1 else "v0"
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "scopus": ROOT / ("data/scopus_" + VER) / "scopus_results.csv",
    "wos":    ROOT / ("data/wos_" + VER) / "wos_results.csv",
    "ieee":   ROOT / ("data/ieee_" + VER) / "ieee_results.csv",
}

def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r'^https?://(dx\.)?doi\.org/', '', d)
    return d

def norm_title(t):
    return re.sub(r'[^a-z0-9 ]', '', (t or "").lower()).strip()

records = []
for src, path in SOURCES.items():
    with open(path, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            records.append({
                "title": row.get("title", ""), "doi": norm_doi(row.get("doi")),
                "authors": row.get("authors", ""), "year": row.get("year", ""),
                "source": row.get("source", ""), "doc_type": row.get("doc_type", ""),
                "db": src,
            })

# pass 1: DOI exact
by_doi, no_doi = {}, []
for r in records:
    if r["doi"]:
        if r["doi"] in by_doi:
            by_doi[r["doi"]]["dbs"].add(r["db"])
        else:
            r["dbs"] = {r["db"]}; by_doi[r["doi"]] = r
    else:
        r["dbs"] = {r["db"]}; no_doi.append(r)

pool = list(by_doi.values())

# pass 2: fuzzy title for DOI-less records (bucketed by first 3 title words)
def bucket(t): return " ".join(norm_title(t).split()[:3])
buckets = defaultdict(list)
for i, p in enumerate(pool):
    buckets[bucket(p["title"])].append(i)

merged_fuzzy = 0
for r in no_doi:
    nt, hit = norm_title(r["title"]), None
    for i in buckets.get(bucket(r["title"]), []):
        p = pool[i]
        try: close_year = abs(int(p["year"]) - int(r["year"])) <= 1
        except (ValueError, TypeError): close_year = True
        if close_year and difflib.SequenceMatcher(None, nt, norm_title(p["title"])).ratio() >= 0.92:
            hit = i; break
    if hit is not None:
        pool[hit]["dbs"] |= r["dbs"]; merged_fuzzy += 1
    else:
        buckets[bucket(r["title"])].append(len(pool)); pool.append(r)

# also fuzzy-merge remaining DOI-less-vs-DOI-less collisions already handled above.
out = ROOT / ("data/pool_" + VER); out.mkdir(exist_ok=True)
with open(out / "pool.csv", "w", newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(["title", "doi", "authors", "year", "source", "doc_type", "dbs"])
    for p in pool:
        w.writerow([p["title"], p["doi"], p["authors"], p["year"], p["source"], p["doc_type"], "|".join(sorted(p["dbs"]))])

report = {
    "identified_per_source": {s: sum(1 for r in records if r["db"] == s) for s in SOURCES},
    "identified_total": len(records),
    "after_dedup": len(pool),
    "duplicates_removed": len(records) - len(pool),
    "fuzzy_merges": merged_fuzzy,
    "in_2_or_3_dbs": sum(1 for p in pool if len(p["dbs"]) > 1),
    "retrieval_date": "2026-07-16",
    "query_version": VER,
}
(out / "pool_report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
