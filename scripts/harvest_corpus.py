"""Harvest a timestamped, local OpenAlex pilot snapshot; no topic classification."""
import argparse
import csv
import getpass
import hashlib
import json
import os
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from corpus_audit import JOURNALS, request, summarize

ROOT = Path(__file__).resolve().parents[1]
KEY_NAME = "OPENALEX_API_KEY"

def read_key(env_path=ROOT / ".env"):
    # Environment takes precedence. Support a simple KEY=value dotenv file.
    value = os.environ.get(KEY_NAME, "").strip()
    if value:
        return value
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8-sig").splitlines():
            name, sep, value = line.strip().removeprefix("export ").partition("=")
            if sep and name.strip() == KEY_NAME:
                value = value.strip()
                if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                    value = value[1:-1]
                if value:
                    return value
    return getpass.getpass("OpenAlex API key (hidden): ").strip()

def abstract_text(index):
    if not index:
        return ""
    positions = {}
    for word, offsets in index.items():
        for offset in offsets:
            if offset in positions:
                raise ValueError("Duplicate abstract token position")
            positions[offset] = word
    return " ".join(positions.get(i, "[MISSING_TOKEN]") for i in range(max(positions) + 1)) if positions else ""

def harvest(key, source_id, start, end):
    filt = (f"primary_location.source.id:{source_id},"
            f"from_publication_date:{start}-01-01,to_publication_date:{end}-12-31")
    cursor, seen, records = "*", set(), {}
    counts, duplicates, pages = [], 0, 0
    while cursor:
        if cursor in seen:
            raise RuntimeError("Repeated pagination cursor; incomplete snapshot")
        seen.add(cursor)
        response = request("works", key, filter=filt, per_page=100, cursor=cursor)
        pages += 1
        counts.append(response["meta"]["count"])
        items = response["results"]
        for work in items:
            wid = work["id"]
            if wid in records:
                duplicates += 1
            else:
                records[wid] = work
        cursor = response["meta"].get("next_cursor")
        if not items:
            break
        time.sleep(0.15)
    return list(records.values()), {
        "filter": filt, "pages": pages, "api_counts": sorted(set(counts)),
        "duplicates": duplicates, "unique_records": len(records),
        "count_matches": bool(counts) and all(n == len(records) for n in counts),
    }

def index_row(w, journal, group, sid):
    biblio = w.get("biblio") or {}
    oa = w.get("open_access") or {}
    refs = w.get("referenced_works") or []
    return {
        "openalex_id": w["id"], "doi": w.get("doi"), "journal": journal,
        "group": group, "source_id": sid, "type": w.get("type"),
        "title": w.get("title"), "abstract": abstract_text(w.get("abstract_inverted_index")),
        "publication_year": w.get("publication_year"), "publication_date": w.get("publication_date"),
        "language": w.get("language"), "volume": biblio.get("volume"), "issue": biblio.get("issue"),
        "first_page": biblio.get("first_page"), "last_page": biblio.get("last_page"),
        "authors_json": json.dumps([a.get("author") for a in (w.get("authorships") or [])], ensure_ascii=False),
        "topics_json": json.dumps(w.get("topics") or [], ensure_ascii=False),
        "reference_count": len(refs), "referenced_works_json": json.dumps(refs),
        "cited_by_count": w.get("cited_by_count"), "is_oa": oa.get("is_oa"),
        "oa_url": oa.get("oa_url"),
    }

def write_csv(path, rows):
    if not rows:
        raise RuntimeError(f"No rows for {path.name}")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=2015)
    parser.add_argument("--end", type=int, default=2025)
    parser.add_argument("--baseline", type=Path, default=ROOT / "outputs" / "corpus_audit.json")
    args = parser.parse_args()
    if not 1900 <= args.start <= args.end <= datetime.now(timezone.utc).year:
        parser.error("Invalid year range.")
    baseline = {}
    if args.baseline.is_file():
        old = json.loads(args.baseline.read_text(encoding="utf-8"))
        if (old["start_year"], old["end_year"]) != (args.start, args.end):
            parser.error("Baseline year range differs; supply a matching baseline.")
        baseline = {d["source_id"]: d for d in old["journal_audits"]}
    key = read_key()
    if not key:
        parser.error("API key required.")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run = ROOT / "data" / "raw" / stamp
    run.mkdir(parents=True, exist_ok=False)
    manifest = {"schema_version": 1, "started_at_utc": stamp, "status": "incomplete",
                "source": "OpenAlex", "start_year": args.start, "end_year": args.end,
                "baseline_available": bool(baseline), "journals": []}
    manifest_path = run / "manifest.json"
    def save_manifest():
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    save_manifest()
    rows, annual, article_rows, all_ids, all_dois = [], [], [], Counter(), Counter()
    for journal, issn, group in JOURNALS:
        print(f"Harvesting {journal} ...", flush=True)
        source = request("sources/issn:" + issn, key)
        if issn not in (source.get("issn") or []) and issn != source.get("issn_l"):
            raise RuntimeError(f"Unexpected ISSN for {journal}")
        sid = source["id"].rsplit("/", 1)[-1]
        works, diag = harvest(key, sid, args.start, args.end)
        if not works:
            raise RuntimeError(f"No records for {journal}")
        raw_path = run / f"{sid}.jsonl"
        with raw_path.open("w", encoding="utf-8", newline="\n") as handle:
            for work in works:
                handle.write(json.dumps(work, ensure_ascii=False) + "\n")
        all_ids.update(w["id"] for w in works)
        all_dois.update(w["doi"].strip().lower() for w in works if w.get("doi"))
        articles = [w for w in works if w.get("type") == "article"]
        article_rows.extend(index_row(w, journal, group, sid) for w in articles)
        base = {"journal": journal, "group": group, "source_id": sid}
        rows.append({**base, "all_records": len(works), **summarize(articles)})
        for year in range(args.start, args.end + 1):
            annual.append({**base, "year": year, **summarize(
                [w for w in articles if w.get("publication_year") == year])})
        previous = baseline.get(sid, {}).get("unique_records")
        manifest["journals"].append({
            **base, "issn": issn, "resolved_title": source.get("display_name"), **diag,
            "raw_file": raw_path.name, "sha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
            "types": dict(Counter(w.get("type") or "unknown" for w in works)),
            "baseline_records": previous,
            "delta_from_baseline": len(works) - previous if previous is not None else None,
            "articles": len(articles),
        })
        save_manifest()
        print(f"  {len(works)} records / {len(articles)} articles", flush=True)
    write_csv(run / "articles.csv", article_rows)
    write_csv(run / "coverage_by_journal.csv", rows)
    write_csv(run / "coverage_by_year.csv", annual)
    manifest.update({
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete",
        "total_records": sum(all_ids.values()), "unique_work_ids": len(all_ids),
        "cross_journal_duplicate_ids": {k: v for k, v in all_ids.items() if v > 1},
        "repeated_dois": {k: v for k, v in all_dois.items() if v > 1},
        "total_articles": len(article_rows),
        "all_counts_match": all(j["count_matches"] for j in manifest["journals"]),
    })
    save_manifest()
    print(f"Snapshot: {run}")
    if not manifest["all_counts_match"] or manifest["cross_journal_duplicate_ids"]:
        print("WARNING: inspect manifest before analysis; no silent cross-journal deduplication.")

if __name__ == "__main__":
    main()
