#!/usr/bin/env python3
"""Recall check of the scripted query against known-relevant studies.

Two benchmarks are kept apart:

  frozen61  The 61-study reference map as it stood on 2026-07-16, when the
            query was calibrated (v0 -> v1 -> v2). This is the benchmark behind
            the 46% -> 85% -> 90% recall figures reported in the paper and in
            query_log.md. It is stored in benchmark/recall_benchmark_61.csv and
            is never regenerated.
  current   The mapped corpus as released (55 studies), read from the
            Design-OS search
            (design-os/lit/references.bib and visuals/table1-data.md).

arXiv-only preprints are not indexed by Scopus/WoS/IEEE and are reported
separately (expected misses). Recall is quoted on the peer-reviewed subset.

Usage (from the prisma-slr folder):
    python3 scripts/recall_check.py [VER] [--benchmark frozen61|current|both]
VER is the pool version (default v2, the registered query).
"""
import argparse, csv, re, difflib, json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("ver", nargs="?", default="v2")
ap.add_argument("--benchmark", choices=["frozen61", "current", "both"], default="both")
args = ap.parse_args()

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
FROZEN = ROOT / "benchmark/recall_benchmark_61.csv"
BIB = REPO / "design-os/lit/references.bib"
DATA = REPO / "design-os/specs/2026-07-15-genai-equipment-automation-review/visuals/table1-data.md"
POOL = ROOT / ("data/pool_" + args.ver) / "pool.csv"


def norm_title(t):
    t = re.sub(r'\\href\{[^}]*\}', '', t or "")
    return re.sub(r'[^a-z0-9 ]', '', re.sub(r'\\.|[{}~$]', '', t.lower())).strip()


def load_frozen():
    with open(FROZEN, newline='', encoding='utf-8') as f:
        return [dict(key=r["key"], tier=r["tier"], arxiv=r["arxiv"] == "yes",
                     doi=r["doi"].lower(), title=r["title"]) for r in csv.DictReader(f)]


def load_current():
    bib = BIB.read_text(encoding='utf-8')
    out = []
    for line in DATA.read_text(encoding='utf-8').splitlines():
        m = re.match(r'\| ([a-z][a-zA-Z0-9_]+) \| D[1-6] \| \S+ \| [^|]+ \| \S+ \| (\S+) \|', line)
        if not m or m.group(2) == "VP":
            continue
        key, tier = m.groups()
        e = re.search(rf'@\w+{{{re.escape(key)},.*?\n}}\n', bib, re.S)
        e = e.group(0) if e else ""
        t = re.search(r'title\s*=\s*{(.+)}', e)
        d = re.search(r'doi\s*=\s*{([^}]+)}', e)
        out.append(dict(key=key, tier=tier, arxiv=bool(re.search('arXiv', e)),
                        doi=d.group(1).lower() if d else "", title=t.group(1) if t else ""))
    return out


pool_doi, pool_titles = set(), []
with open(POOL, newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row["doi"]:
            pool_doi.add(row["doi"].lower())
        pool_titles.append(norm_title(row["title"]))


def check(name, studies):
    found, missed_pr, missed_pp = [], [], []
    for s in studies:
        hit = bool(s["doi"]) and s["doi"] in pool_doi
        if not hit:
            nt = norm_title(s["title"])
            hit = any(difflib.SequenceMatcher(None, nt, pt).ratio() >= 0.90
                      for pt in pool_titles if abs(len(pt) - len(nt)) < 30)
        if hit:
            found.append(s["key"])
        elif s["tier"] == "PP" or s["arxiv"]:
            missed_pp.append(s["key"])
        else:
            missed_pr.append(s["key"])
    peer = [s["key"] for s in studies if s["tier"] == "PR"]
    pr_found = [k for k in found if k in set(peer)]
    print(f"=== benchmark: {name} (pool {args.ver}) ===")
    print(json.dumps({
        "known_relevant": len(studies),
        "retrieved": len(found),
        "missed_preprints_expected": len(missed_pp),
        "missed_peer_reviewed": len(missed_pr),
    }, indent=2))
    print("Missed preprints (expected, not database-indexed):", ", ".join(missed_pp) or "none")
    print("Missed peer-reviewed:", ", ".join(missed_pr) or "none")
    print(f"Recall on peer-reviewed subset: {len(pr_found)}/{len(peer)} = "
          f"{len(pr_found) / max(1, len(peer)):.0%}\n")


if args.benchmark in ("frozen61", "both"):
    check("frozen61 (query calibration, 2026-07-16)", load_frozen())
if args.benchmark in ("current", "both"):
    check("current (released 55-study corpus)", load_current())
