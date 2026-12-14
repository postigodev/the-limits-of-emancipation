"""Phase 0: audit OpenAlex metadata availability, not thematic prevalence."""
import argparse
import csv
import getpass
import json
import os
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

JOURNALS = [
    ("Historical Materialism", "1465-4466", "generalist_marxist"),
    ("Rethinking Marxism", "0893-5696", "generalist_marxist"),
    ("Science & Society", "0036-8237", "generalist_marxist"),
    ("Capitalism Nature Socialism", "1045-5752", "ecosocialist"),
    ("Animal Studies Journal", "2201-3008", "animal_studies"),
]
FIELDS = "id,doi,publication_year,type,abstract_inverted_index,referenced_works,open_access"

def request(path, key, **params):
    url = "https://api.openalex.org/" + path
    if params:
        url += "?" + urlencode(params)
    req = Request(url, headers={"Authorization": "Bearer " + key,
                                "User-Agent": "limits-of-emancipation-pilot/0.1",
                                "Accept": "application/json"})
    for attempt in range(4):
        try:
            with urlopen(req, timeout=45) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code not in (500, 502, 503, 504) or attempt == 3:
                raise RuntimeError(f"OpenAlex HTTP {exc.code} at {path}") from None
        except (URLError, TimeoutError):
            if attempt == 3:
                raise RuntimeError(f"Network failure at {path}") from None
        time.sleep(2 ** attempt)

def summarize(works):
    n = len(works)
    counts = {
        "records": n,
        "with_doi": sum(bool(w.get("doi")) for w in works),
        "with_abstract": sum(bool(w.get("abstract_inverted_index")) for w in works),
        "with_nonempty_references": sum(bool(w.get("referenced_works")) for w in works),
        "marked_open_access": sum((w.get("open_access") or {}).get("is_oa") is True for w in works),
        "unknown_open_access": sum((w.get("open_access") or {}).get("is_oa") is None for w in works),
    }
    for field in ("with_doi", "with_abstract", "with_nonempty_references", "marked_open_access"):
        counts[field + "_pct"] = round(100 * counts[field] / n, 2) if n else None
    return counts

def collect(key, source_id, start, end):
    filt = (f"primary_location.source.id:{source_id},"
            f"from_publication_date:{start}-01-01,to_publication_date:{end}-12-31")
    cursor = "*"
    seen_cursors = set()
    records = {}
    api_count = None
    duplicates = 0
    while cursor:
        if cursor in seen_cursors:
            raise RuntimeError("Repeated pagination cursor; audit incomplete.")
        seen_cursors.add(cursor)
        page = request("works", key, filter=filt, select=FIELDS, per_page=100, cursor=cursor)
        if api_count is None:
            api_count = page["meta"]["count"]
        items = page["results"]
        for work in items:
            work_id = work["id"]
            if work_id in records:
                duplicates += 1
            records[work_id] = work
        if not items:
            break
        cursor = page["meta"].get("next_cursor")
        time.sleep(0.15)
    return list(records.values()), api_count, duplicates

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=2015)
    parser.add_argument("--end", type=int, default=2025)
    parser.add_argument("--output", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    if not 1900 <= args.start <= args.end <= datetime.now(timezone.utc).year:
        parser.error("Invalid year range.")
    key = os.environ.get("OPENALEX_API_KEY") or getpass.getpass("OpenAlex API key (hidden): ")
    if not key.strip():
        parser.error("An API key is required.")
    key = key.strip()
    rows, details = [], []
    for name, issn, group in JOURNALS:
        print(f"Auditing {name} ...", flush=True)
        source = request("sources/issn:" + issn, key)
        if issn not in (source.get("issn") or []) and issn != source.get("issn_l"):
            raise RuntimeError(f"Unexpected ISSN for {name}")
        sid = source["id"].rsplit("/", 1)[-1]
        works, api_count, duplicates = collect(key, sid, args.start, args.end)
        articles = [w for w in works if w.get("type") == "article"]
        base = {"journal": name, "group": group, "issn": issn, "source_id": sid}
        for scope, subset in (("all_records", works), ("openalex_article", articles)):
            rows.append({**base, "scope": scope, **summarize(subset)})
        details.append({**base, "resolved_title": source.get("display_name"),
                        "api_count": api_count, "unique_records": len(works),
                        "duplicate_records": duplicates,
                        "count_matches": api_count == len(works),
                        "types": dict(Counter(w.get("type") or "unknown" for w in works)),
                        "year_counts": {str(y): sum(w.get("publication_year") == y for w in works)
                                        for y in range(args.start, args.end + 1)},
                        "article_year_counts": {str(y): sum(w.get("publication_year") == y for w in articles)
                                                for y in range(args.start, args.end + 1)}})
        print(f"  {len(works)} unique records; {len(articles)} article-type records.", flush=True)
    args.output.mkdir(parents=True, exist_ok=True)
    report = {"retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
              "start_year": args.start, "end_year": args.end,
              "source": "OpenAlex", "journal_audits": details, "coverage": rows}
    (args.output / "corpus_audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with (args.output / "corpus_audit.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("Audit written to", args.output)
    if any(not d["count_matches"] for d in details):
        print("WARNING: API counts differ from retrieved unique records; investigate before use.")

if __name__ == "__main__":
    main()
