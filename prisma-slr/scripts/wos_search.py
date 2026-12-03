"""Run a registered Boolean query through the Web of Science API (Starter or Lite).

Usage:
    # Put your key in .env (WOS_API_KEY=...), or:
    export WOS_API_KEY="your-key-here"
    python wos_search.py --query-file queries/wos_v2.txt --count-only
    python wos_search.py --query-file queries/wos_v2.txt --out-dir data/wos_v2
    python wos_search.py --query-file queries/wos_v2.txt --api lite   # legacy Lite API

The query is always read from a file in queries/. Output: wos_results.csv and
.json in --out-dir.

Notes:
    - The key must be a Clarivate developer key (https://developer.clarivate.com)
      with a plan for whichever API you pass to --api:
        starter  https://developer.clarivate.com/apis/wos-starter (default;
                 subscriber plan = 5,000 requests/day, public plan = 50/day)
        lite     https://developer.clarivate.com/apis/woslite (deprecated but
                 functional; often the one already available to subscribing
                 institutions; returns no times-cited counts)
      Both return the same screening-level fields otherwise (title, authors,
      year, source, DOI, UT). Abstracts need the separately licensed Expanded API.
    - Queries use WoS advanced-search syntax (TS=(...) is the topic field,
      the counterpart of Scopus TITLE-ABS-KEY). Bare quoted stems match exact
      words only, so truncation needs an explicit * with at least three
      characters before it.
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

STARTER_URL = "https://api.clarivate.com/apis/wos-starter/v1/documents"
LITE_URL = "https://wos-api.clarivate.com/api/woslite"

CSV_FIELDS = [
    "ut", "doi", "title", "authors", "year", "source", "volume",
    "issue", "pages", "cited_by", "doc_type", "wos_url",
]


def get_api_key() -> str:
    key = os.environ.get("WOS_API_KEY", "").strip()
    if not key:
        # .env key name is matched case-insensitively (WOS_API_KEY, WoS_API_KEY, ...)
        env_file = {k.upper(): v for k, v in load_env_file().items()}
        key = env_file.get("WOS_API_KEY", "")
    if not key or key == "Add your API key":
        sys.exit(
            "No API key found. Paste your key into .env "
            "(WOS_API_KEY=...) or run:  export WOS_API_KEY='...'"
        )
    return key


def check_status(resp: requests.Response) -> None:
    if resp.status_code == 401:
        sys.exit("401 Unauthorized: check the API key.")
    if resp.status_code == 403:
        sys.exit(
            "403 Forbidden: this key has no plan for this API (Starter vs Lite "
            "entitlements are separate), or the plan request is still pending."
        )
    if resp.status_code == 429:
        sys.exit("429: request quota or per-second throttle exceeded for this key.")
    if resp.status_code == 400:
        detail = ""
        try:
            body = resp.json()
            detail = body.get("error", {}).get("details", "") or body.get("message", "")
        except Exception:
            pass
        sys.exit(f"400 Bad Request ({detail or 'no detail'}): WoS rejected the query syntax.")
    resp.raise_for_status()


# --- Starter API -----------------------------------------------------------

def starter_fetch_page(session: requests.Session, query: str, page: int, page_size: int) -> dict:
    resp = session.get(
        STARTER_URL,
        params={"q": query, "db": "WOS", "page": page, "limit": page_size},
        timeout=60,
    )
    check_status(resp)
    return resp.json()


def starter_hit_to_row(hit: dict) -> dict:
    uid = hit.get("uid", "")
    source = hit.get("source") or {}
    authors = (hit.get("names") or {}).get("authors") or []
    citations = hit.get("citations") or []
    wos_citations = next((c.get("count") for c in citations if c.get("db") == "WOS"), "")
    return {
        "ut": uid,
        "doi": (hit.get("identifiers") or {}).get("doi", "") or "",
        "title": hit.get("title", "") or "",
        "authors": "; ".join(a.get("displayName", "") for a in authors),
        "year": str(source.get("publishYear") or ""),
        "source": source.get("sourceTitle", "") or "",
        "volume": source.get("volume", "") or "",
        "issue": source.get("issue", "") or "",
        "pages": (source.get("pages") or {}).get("range", "") or "",
        "cited_by": wos_citations,
        "doc_type": "; ".join(hit.get("types") or []),
        "wos_url": (hit.get("links") or {}).get("record", "")
                   or (f"https://www.webofscience.com/wos/woscc/full-record/{uid}" if uid else ""),
    }


def starter_fetch_all(session: requests.Session, query: str, page_size: int) -> tuple[list[dict], int]:
    results = starter_fetch_page(session, query, page=1, page_size=page_size)
    total = int(results["metadata"]["total"])
    rows: list[dict] = []
    page = 1
    while True:
        hits = results.get("hits", [])
        if not hits:
            break
        rows.extend(starter_hit_to_row(h) for h in hits)
        print(f"  fetched {len(rows)}/{total}", end="\r", flush=True)
        if len(rows) >= total:
            print()
            break
        page += 1
        time.sleep(0.5)
        results = starter_fetch_page(session, query, page=page, page_size=page_size)
    return rows, total


# --- Lite API ---------------------------------------------------------------

def lite_field(group: dict | None, key: str) -> str:
    """Lite wraps every value in a single-element list; unwrap and join."""
    values = (group or {}).get(key) or []
    return "; ".join(str(v) for v in values)


def lite_fetch_page(session: requests.Session, query: str, first_record: int, page_size: int) -> dict:
    resp = session.get(
        LITE_URL,
        params={
            "databaseId": "WOS",
            "usrQuery": query,
            "firstRecord": first_record,
            "count": page_size,
        },
        timeout=60,
    )
    check_status(resp)
    return resp.json()


def lite_record_to_row(rec: dict) -> dict:
    ut = rec.get("UT", "")
    source = rec.get("Source") or {}
    return {
        "ut": ut,
        "doi": lite_field(rec.get("Other"), "Identifier.Doi"),
        "title": lite_field(rec.get("Title"), "Title"),
        "authors": lite_field(rec.get("Authors"), "Authors"),
        "year": lite_field(source, "Published.BiblioYear"),
        "source": lite_field(source, "SourceTitle"),
        "volume": lite_field(source, "Volume"),
        "issue": lite_field(source, "Issue"),
        "pages": lite_field(source, "Pages"),
        "cited_by": "",  # Lite does not return times-cited counts
        "doc_type": lite_field(rec.get("Doctype"), "Doctype"),
        "wos_url": f"https://www.webofscience.com/wos/woscc/full-record/{ut}" if ut else "",
    }


def lite_fetch_all(session: requests.Session, query: str, page_size: int) -> tuple[list[dict], int]:
    results = lite_fetch_page(session, query, first_record=1, page_size=page_size)
    total = int(results["QueryResult"]["RecordsFound"])
    rows: list[dict] = []
    while True:
        records = results.get("Data") or []
        if not records:
            break
        rows.extend(lite_record_to_row(r) for r in records)
        print(f"  fetched {len(rows)}/{total}", end="\r", flush=True)
        if len(rows) >= total:
            print()
            break
        time.sleep(0.6)  # Lite throttles at 2 requests/second
        results = lite_fetch_page(session, query, first_record=len(rows) + 1, page_size=page_size)
    return rows, total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--api", choices=["starter", "lite"], default="starter",
                        help="which WoS API the key is entitled to (default: starter)")
    parser.add_argument("--query-file", type=Path, required=True,
                        help="file containing the WoS query (see queries/)")
    parser.add_argument("--count-only", action="store_true", help="print total hit count and exit")
    parser.add_argument("--page-size", type=int, default=None,
                        help="results per request (max 50 on starter, 100 on lite)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="output directory (default: data/wos)")
    args = parser.parse_args()
    if args.page_size is None:
        args.page_size = 100 if args.api == "lite" else 50
    if args.out_dir is None:
        args.out_dir = Path(__file__).resolve().parents[1] / "data" / "wos"
    query = args.query_file.read_text().strip()

    session = requests.Session()
    session.headers.update({
        "X-ApiKey": get_api_key(),
        "Accept": "application/json",
    })

    if args.api == "lite":
        first = lite_fetch_page(session, query, first_record=1, page_size=1)
        total = int(first["QueryResult"]["RecordsFound"])
    else:
        first = starter_fetch_page(session, query, page=1, page_size=1)
        total = int(first["metadata"]["total"])
    print(f"Web of Science ({args.api}) reports {total} results for the query.")
    if args.count_only or total == 0:
        return

    fetch_all = lite_fetch_all if args.api == "lite" else starter_fetch_all
    rows, _ = fetch_all(session, query, args.page_size)
    rows, dropped = dedupe(rows)
    print(f"{len(rows)} unique records ({dropped} duplicates removed).")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    stem = "wos_results"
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
