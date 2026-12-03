#!/usr/bin/env python3
"""Deterministic pre-filter (screening_criteria.md R1-R3) applied before
LLM title/abstract screening. Emits the screening-ready set and a count
report for the PRISMA flow diagram.

Usage: python3 scripts/prefilter.py v2   (from pipeline root)
Out:   data/screening_<VER>/to_screen.csv, prefiltered_out.csv, prefilter_report.json
"""
import csv, json, re, sys
from pathlib import Path

VER = sys.argv[1] if len(sys.argv) > 1 else "v2"
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / ("data/pool_" + VER) / "pool_abstracts.csv"
OUT = ROOT / ("data/screening_" + VER)
OUT.mkdir(exist_ok=True)

R1_TYPES = {"conference review", "editorial", "note", "meeting", "book",
            "books", "short survey"}
R2_PAT = re.compile(r'\b(retract(ed|ion)|erratum|corrigendum|correction to)\b', re.I)
# R3: title contains no ASCII letters at all, or is dominated by CJK/Cyrillic
R3_PAT = re.compile(r'[一-鿿぀-ヿ가-힯Ѐ-ӿ]')

def r3_non_english(title):
    letters = re.findall(r'[A-Za-z]', title)
    return len(letters) < 0.3 * max(1, len(title.replace(" ", ""))) and bool(R3_PAT.search(title))

rows = list(csv.DictReader(open(SRC, newline='', encoding='utf-8')))
keep, dropped = [], []
for r in rows:
    dt = (r["doc_type"] or "").strip().lower()
    if dt in R1_TYPES:
        r["prefilter"] = "R1:" + dt; dropped.append(r)
    elif R2_PAT.search(r["title"]):
        r["prefilter"] = "R2:retraction/erratum"; dropped.append(r)
    elif r3_non_english(r["title"]):
        r["prefilter"] = "R3:non-english"; dropped.append(r)
    else:
        keep.append(r)

hdr = ["title", "doi", "authors", "year", "source", "doc_type", "dbs", "abstract"]
with open(OUT / "to_screen.csv", "w", newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(["rec_id"] + hdr)
    for i, r in enumerate(keep):
        w.writerow([f"{VER}-{i:05d}"] + [r[h] for h in hdr])
with open(OUT / "prefiltered_out.csv", "w", newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(["prefilter"] + hdr)
    for r in dropped:
        w.writerow([r["prefilter"]] + [r[h] for h in hdr])

from collections import Counter
report = {
    "input": len(rows),
    "removed_prefilter": len(dropped),
    "by_rule": dict(Counter(r["prefilter"].split(":")[0] for r in dropped)),
    "by_reason": dict(Counter(r["prefilter"] for r in dropped)),
    "to_screen": len(keep),
    "with_abstract": sum(1 for r in keep if r["abstract"].strip()),
}
(OUT / "prefilter_report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
