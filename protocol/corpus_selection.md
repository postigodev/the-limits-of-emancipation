# Corpus selection and data provenance

Version: 0.1 | 2026-12-14 | Draft

## Sampling frame

Use a purposive, venue-defined pilot. No probability sample of socialist thought is claimed. Selection preceded the first metadata harvest, but the protocol was written after exploratory inspection.

| Journal | ISSN used | OpenAlex source | Role |
| --- | --- | --- | --- |
| Historical Materialism | 1465-4466 | S165431477 | Generalist Marxist |
| Rethinking Marxism | 0893-5696 | S33125897 | Generalist Marxist |
| Science & Society | 0036-8237 | S131679521 | Generalist Marxist |
| Capitalism Nature Socialism | 1045-5752 | S6878824 | Ecosocialist comparison |
| Animal Studies Journal | 2201-3008 | S2764739328 | Animal studies comparison |

The comparison venues are purposively specialized, not representative samples of their respective fields. Animal Studies Journal is not assumed to be socialist. Group differences may reflect individual journal effects and editorial specialization.

Before expanding the corpus, document each venue's scope, history and inclusion rationale from editorial sources. Independently evaluate whether canonical, pedagogical or institutional indicators support any broader claim about mainstream status. Do not select or exclude venues because of observed animal-topic rates.

## Records and time window

- OpenAlex primary location source ID; publication dates 2015-01-01 through 2025-12-31 inclusive.
- Initial candidate set: OpenAlex type=article. Preserve all raw work types for audit.
- Intended article set: substantive scholarly research or theoretical articles, including review essays only when they constitute substantive scholarly contributions. Exclude book reviews, editorials, corrections, front matter, announcements and conference abstracts from the primary article analysis; record reasons. Analyze excluded discourse separately if relevant.
- English-language texts form the primary content-analysis scope. Check language using actual text when uncertain; do not infer from journal or missing metadata. Report unknown or non-English separately. Retain all records in the acquisition audit.
- Use OpenAlex work ID for record identity and normalized DOI as secondary cross-check; flag duplicates, conflicting versions and ambiguous venue assignments for review rather than silently dropping them.
- Primary time variable: OpenAlex publication_year. Retain volume, issue and publisher dates; compare issue-year analysis where available. Document boundary changes and online-first records.

## Pilot snapshot

Manifest for run 20261214T201903245510Z reports 2,499 unique records, 1,820 OpenAlex article-type records, no repeated IDs or DOIs and agreement with the initial audit. This is a retrieval baseline, not a final validated denominator.

Retain raw JSONL files, hashes and manifest locally. Record extraction date, script commit, filters and transformations. Do not publish API keys, raw abstracts or third-party text without checking rights. Publish reproducible scripts, permitted derived data and aggregate diagnostics.

## Validation against publishers

Before freezing the analytic corpus:

1. Validate snapshot hashes, record identities, types, reconstructed abstracts and all derived coverage tables.
2. Independently enumerate publisher issue tables of contents for all five venues and years where feasible; include online-first lists if needed. Record URL, retrieval date and source availability. If enumeration is impracticable, use a documented stratified issue audit across years and journals and explicitly limit coverage claims.
3. Match by DOI, then normalized title and author/year, with manual resolution of ambiguous matches. Report publisher-only, OpenAlex-only, matched and unresolved records; compare against publisher-eligible article counts.
4. Check document types and dates. Retain a reconciliation table with evidence and inclusion decisions. Investigate anomalous year counts rather than attributing them to ideology.
5. Measure title, abstract, indexed-reference and OA availability by journal/year. Attempt lawful abstract enrichment through publisher pages or Crossref when missing; track provenance and conflicts. Do not overwrite raw fields.
6. Freeze a versioned eligibility table, coverage report and analytic dataset after review.

Coverage gates: no unexplained integrity discrepancies; disclose incomplete publisher enumeration and unresolved matches; flag any journal-period with abstract availability below 80% for mandatory separate coverage and sensitivity reporting. This 80% flag is an operational choice, not a guarantee of unbiased measurement. Keep Science & Society in the audit regardless. If missingness prevents credible comparison, narrow the estimand or report the comparison as inconclusive instead of treating missing abstracts as negatives.
