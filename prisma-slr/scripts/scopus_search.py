"""Run a registered Boolean query through the Scopus Search API.

Usage:
    # Put your key in .env (SCOPUS_API_KEY=...), or:
    export SCOPUS_API_KEY="your-key-here"
    python scopus_search.py --query-file queries/scopus_v2.txt --count-only
    python scopus_search.py --query-file queries/scopus_v2.txt --out-dir data/scopus_v2

The query is always read from a file in queries/, so the string that was run
is the string that is archived. Output: scopus_results.csv and .json in --out-dir.

Notes:
    - The key must be an Elsevier developer key (https://dev.elsevier.com).
    - Full record access (and cursor pagination) requires running from an
      institutional network or an insttoken; otherwise Scopus falls back to
      the STANDARD view with basic fields, which is still enough for
      screening (title, authors, year, source, DOI, EID).
    - Scopus Search API quota is typically 20,000 requests/week at
      <= 9 requests/second; this script stays far below that.
"""

import argparse
import csv
import json
import os
import sys
import time
from datetime import date
from pathlib import Path

import requests

BASE_URL = "https://api.elsevier.com/content/search/scopus"

CSV_FIELDS = [
    "eid", "doi", "title", "authors", "year", "source", "volume",
    "issue", "pages", "cited_by", "doc_type", "open_access", "scopus_url",
]


def load_env_file() -> dict[str, str]:
    """Read KEY=VALUE pairs from .env, if present."""
    env_path = Path(__file__).resolve().parents[1] / ".env"
    values: dict[str, str] = {}
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                values[key.strip()] = value.strip().strip("'\"")
    return values


def get_credentials() -> tuple[str, str]:
    """API key (+ optional insttoken) from the environment, else .env."""
    env_file = load_env_file()
    key = os.environ.get("SCOPUS_API_KEY", "").strip() or env_file.get("SCOPUS_API_KEY", "")
    insttoken = os.environ.get("SCOPUS_INSTTOKEN", "").strip() or env_file.get("SCOPUS_INSTTOKEN", "")
    if not key or key == "Add your API key":
        sys.exit(
            "No API key found. Paste your key into .env "
            "(SCOPUS_API_KEY=...) or run:  export SCOPUS_API_KEY='...'"
        )
    return key, insttoken


def fetch_page(session: requests.Session, query: str, start: int, page_size: int) -> dict:
    resp = session.get(
        BASE_URL,
        params={
            "query": query,
            "start": start,
            "count": page_size,
            "view": "STANDARD",
            "sort": "-coverDate",
        },
        timeout=60,
    )
    if resp.status_code == 401:
        sys.exit("401 Unauthorized: check the API key.")
    if resp.status_code == 403:
        detail = ""
        try:
            detail = resp.json()["service-error"]["status"]["statusText"]
        except Exception:
            pass
        sys.exit(
            f"403 Forbidden ({detail or 'no detail'}): key lacks entitlement "
            "for this request. Run from the campus network / VPN, or request "
            "an insttoken from Elsevier."
        )
    if resp.status_code == 429:
        sys.exit("429: weekly API quota exhausted for this key.")
    resp.raise_for_status()
    return resp.json()["search-results"]


def entry_to_row(entry: dict) -> dict:
    eid = entry.get("eid", "")
    return {
        "eid": eid,
        "doi": entry.get("prism:doi", ""),
        "title": entry.get("dc:title", ""),
        "authors": entry.get("dc:creator", ""),  # STANDARD view: first author only
        "year": (entry.get("prism:coverDate") or "")[:4],
        "source": entry.get("prism:publicationName", ""),
        "volume": entry.get("prism:volume", ""),
        "issue": entry.get("prism:issueIdentifier", ""),
        "pages": entry.get("prism:pageRange", ""),
        "cited_by": entry.get("citedby-count", ""),
        "doc_type": entry.get("subtypeDescription", ""),
        "open_access": entry.get("openaccessFlag", ""),
        "scopus_url": f"https://www.scopus.com/record/display.uri?eid={eid}&origin=resultslist" if eid else "",
    }


def fetch_all(session: requests.Session, query: str, page_size: int, label: str = "") -> tuple[list[dict], int]:
    """Fetch every reachable record for one query (start+count caps out at 5000)."""
    results = fetch_page(session, query, start=0, page_size=page_size)
    total = int(results["opensearch:totalResults"])
    reachable = min(total, 5000)
    rows: list[dict] = []
    while reachable:
        entries = results.get("entry", [])
        if not entries or "error" in entries[0]:
            break
        rows.extend(entry_to_row(e) for e in entries)
        print(f"  {label}fetched {len(rows)}/{reachable}", end="\r", flush=True)
        if len(rows) >= reachable:
            print()
            break
        time.sleep(0.15)  # stay under 9 req/s
        results = fetch_page(session, query, start=len(rows), page_size=page_size)
    return rows, total


def dedupe(rows: list[dict]) -> tuple[list[dict], int]:
    """Drop duplicates by DOI first, then by normalized title."""
    seen_doi: set[str] = set()
    seen_title: set[str] = set()
    unique: list[dict] = []
    dropped = 0
    for row in rows:
        doi = row["doi"].lower().strip()
        title = "".join(ch for ch in row["title"].lower() if ch.isalnum())
        if (doi and doi in seen_doi) or (title and title in seen_title):
            dropped += 1
            continue
        if doi:
            seen_doi.add(doi)
        if title:
            seen_title.add(title)
        unique.append(row)
    return unique, dropped


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--query-file", type=Path, required=True,
                        help="file containing the Scopus query (see queries/)")
    parser.add_argument("--count-only", action="store_true", help="print total hit count and exit")
    parser.add_argument("--page-size", type=int, default=25, help="results per request (max 25 on STANDARD view)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="output directory (default: data/scopus)")
    args = parser.parse_args()
    if args.out_dir is None:
        args.out_dir = Path(__file__).resolve().parents[1] / "data" / "scopus"
    query = args.query_file.read_text().strip()

    api_key, insttoken = get_credentials()
    session = requests.Session()
    session.headers.update({
        "X-ELS-APIKey": api_key,
        "Accept": "application/json",
    })
    if insttoken:
        session.headers["X-ELS-Insttoken"] = insttoken

    first = fetch_page(session, query, start=0, page_size=args.page_size)
    total = int(first["opensearch:totalResults"])
    print(f"Scopus reports {total} results for the query.")
    if args.count_only or total == 0:
        return

    if total <= 5000:
        rows, _ = fetch_all(session, query, args.page_size)
    else:
        # Scopus start+count pagination stops at record 5000 per query, so
        # split into one sub-query per publication year and merge.
        print("Over 5000 results: splitting the query by publication year.")
        rows = []
        for year in range(date.today().year + 2, 1959, -1):
            sub_rows, sub_total = fetch_all(
                session, f"({query}) AND PUBYEAR = {year}", args.page_size, label=f"{year}: "
            )
            if sub_total > 5000:
                print(f"WARNING: {year} alone has {sub_total} results; only the first 5000 were captured.")
            rows.extend(sub_rows)

    rows, dropped = dedupe(rows)
    print(f"{len(rows)} unique records ({dropped} duplicates removed).")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    stem = "scopus_results"
    csv_path = args.out_dir / f"{stem}.csv"
    json_path = args.out_dir / f"{stem}.json"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    json_path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {csv_path}\nWrote {json_path}")


if __name__ == "__main__":
    main()
