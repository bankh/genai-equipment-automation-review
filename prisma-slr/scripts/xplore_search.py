"""Run a registered Boolean query through the IEEE Xplore Metadata Search API.

Usage:
    # Put your key in .env (IEEE_API_KEY=...), or:
    export IEEE_API_KEY="your-key-here"
    python xplore_search.py --query-file queries/ieee_v2.txt --count-only
    python xplore_search.py --query-file queries/ieee_v2.txt --out-dir data/ieee_v2

The query file holds one verbatim querytext string. Output: ieee_results.csv
and .json in --out-dir.

Notes:
    - The key comes from https://developer.ieee.org (Metadata Search plan:
      10 calls/second, 200 calls/day). New keys can take up to ~24 h to
      activate; a 403 right after registration usually just means "wait".
    - Wildcards need >= 3 characters before * and are not supported inside
      quoted phrases, so phrase stems are written out as explicit variants
      in the query file.
"""

import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path

import requests

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scopus_search import dedupe, load_env_file

BASE_URL = "https://ieeexploreapi.ieee.org/api/v1/search/articles"
PAGE_SIZE = 200          # API maximum for max_records

CSV_FIELDS = [
    "article_number", "doi", "title", "authors", "year", "source", "volume",
    "issue", "pages", "cited_by", "doc_type", "open_access", "ieee_url",
]


def get_api_key() -> str:
    key = os.environ.get("IEEE_API_KEY", "").strip() or load_env_file().get("IEEE_API_KEY", "")
    if not key or key == "Add your API key":
        sys.exit(
            "No API key found. Paste your key into .env "
            "(IEEE_API_KEY=...) or run:  export IEEE_API_KEY='...'"
        )
    return key


def fetch_page(session: requests.Session, api_key: str, query: str, start_record: int) -> dict:
    resp = session.get(
        BASE_URL,
        params={
            "apikey": api_key,
            "querytext": query,
            "max_records": PAGE_SIZE,
            "start_record": start_record,
        },
        timeout=60,
    )
    if resp.status_code == 401:
        sys.exit("401 Unauthorized: check the API key.")
    if resp.status_code == 403:
        sys.exit(
            "403 Forbidden: key not active yet (new keys can take ~24 h), "
            "or the daily 200-call quota is exhausted."
        )
    if resp.status_code == 429:
        sys.exit("429: rate limit exceeded (10 calls/second, 200 calls/day).")
    resp.raise_for_status()
    return resp.json()


def article_to_row(article: dict) -> dict:
    number = str(article.get("article_number", "") or "")
    authors = ((article.get("authors") or {}).get("authors")) or []
    start, end = article.get("start_page", ""), article.get("end_page", "")
    return {
        "article_number": number,
        "doi": article.get("doi", "") or "",
        "title": article.get("title", "") or "",
        "authors": "; ".join(a.get("full_name", "") for a in authors),
        "year": str(article.get("publication_year", "") or ""),
        "source": article.get("publication_title", "") or "",
        "volume": str(article.get("volume", "") or ""),
        "issue": str(article.get("issue", "") or ""),
        "pages": f"{start}-{end}" if start and end else (start or ""),
        "cited_by": str(article.get("citing_paper_count", "") or ""),
        "doc_type": article.get("content_type", "") or "",
        "open_access": str(article.get("access_type", "") or ""),
        "ieee_url": article.get("html_url", "")
                    or (f"https://ieeexplore.ieee.org/document/{number}" if number else ""),
    }


def fetch_all(session: requests.Session, api_key: str, query: str, label: str = "") -> tuple[list[dict], int]:
    results = fetch_page(session, api_key, query, start_record=1)
    total = int(results.get("total_records", 0))
    rows: list[dict] = []
    while total:
        articles = results.get("articles") or []
        if not articles:
            break
        rows.extend(article_to_row(a) for a in articles)
        print(f"  {label}fetched {len(rows)}/{total}", end="\r", flush=True)
        if len(rows) >= total:
            print()
            break
        time.sleep(0.15)  # stay under 10 calls/s
        results = fetch_page(session, api_key, query, start_record=len(rows) + 1)
    return rows, total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--query-file", type=Path, required=True,
                        help="file containing a single verbatim querytext (see queries/)")
    parser.add_argument("--count-only", action="store_true", help="print the hit count and exit")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="output directory (default: data/ieee)")
    args = parser.parse_args()
    if args.out_dir is None:
        args.out_dir = Path(__file__).resolve().parents[1] / "data" / "ieee"
    query = args.query_file.read_text().strip()

    api_key = get_api_key()
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})

    if args.count_only:
        total = int(fetch_page(session, api_key, query, start_record=1).get("total_records", 0))
        print(f"IEEE Xplore reports {total} results for the query.")
        return

    rows, _ = fetch_all(session, api_key, query)
    rows, dropped = dedupe(rows)
    print(f"{len(rows)} unique records ({dropped} duplicates removed).")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    stem = "ieee_results"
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
