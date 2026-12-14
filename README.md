# The Limits of Emancipation

An exploratory computational study of the representation and integration of animal-related questions in selected contemporary Marxist and socialist scholarly venues.

## Status

Phase 0 — feasibility. The pilot snapshot has been harvested and inspected. Preliminary patterns remain exploratory; publisher coverage, content validation and the final feasibility decision are pending. The venue sample and questions are provisional, and do not represent all socialist thought.

## Research questions

1. How frequently is animal liberation addressed in the selected generalist venues?
2. How does its representation vary over time and relative to other topics?
3. How is animal liberation scholarship connected to broader citation networks?
4. How are nonhuman animals conceptualized in the selected literature?

## Pilot

The initial metadata audit covers 2015–2025 and five candidate journals: Historical Materialism, Rethinking Marxism, Science & Society, Capitalism Nature Socialism, and Animal Studies Journal. The last is a specialized comparison venue, not a socialist journal by definition.

### Run the audit

Python 3.10+; no third-party dependencies.

```sh
python scripts/corpus_audit.py
```

Enter your OpenAlex API key at the hidden prompt, or supply it through the local OPENALEX_API_KEY environment variable. Never commit credentials.

The script resolves journals by ISSN, retrieves records using cursor pagination, and writes aggregate CSV and JSON diagnostics in outputs/. It reports both all indexed records and the OpenAlex article-type subset, which is not yet a manually verified set of research articles.

Nonempty references are a proxy for indexed-reference availability, not completeness. Open access status is not proof of downloadable full text. Missing abstracts are not evidence of thematic absence. Compare counts and document types with publisher archives before interpreting coverage or selecting a final corpus. Publication dates may differ from issue years.

API documentation: https://help.openalex.org/api/

### Harvest individual records

Place your API key in the repository root's ignored .env file:

```dotenv
OPENALEX_API_KEY=your_key_here
```

The harvester reads the process environment first, then a simple root .env, then prompts without echo. No dependencies beyond Python 3.10+.

```sh
python scripts/harvest_corpus.py
```

Each run creates a new timestamped folder under data/raw/ containing:

- One JSONL file per journal: unmodified OpenAlex work objects.
- articles.csv: article-type records with reconstructed abstracts, bibliographic fields and references.
- coverage_by_journal.csv and coverage_by_year.csv: article-level coverage diagnostics.
- manifest.json: counts, pagination checks, raw-file SHA-256 hashes, repeated identifiers and optional comparison with outputs/corpus_audit.json.

Only use snapshots marked complete, and review count mismatches or repeated IDs before analysis. A complete snapshot is not necessarily a complete publisher archive. The raw data and results remain excluded from Git. No topic classification or citation-network inference is performed yet. Do not redistribute abstracts or other third-party content without checking applicable rights.

## Research protocol (v0.1 — draft)

- [Research questions and hypotheses](protocol/research_questions.md)
- [Corpus selection and provenance](protocol/corpus_selection.md)
- [Content coding codebook](protocol/codebook.md)
- [Analysis plan](protocol/analysis_plan.md)

This protocol was drafted after pilot data inspection; it is not a preregistration. Review it before freezing the corpus or running the main analysis.

## Starting literature

- Leese, E. A. (2026). The Political Left and the Overlooked Power of Veganism. https://doi.org/10.14453/asj.1641
- Dickstein et al. Veganism as Left Praxis. https://doi.org/10.1080/10455752.2020.1837895

The study tests descriptive claims; it does not assume that animal liberation is marginalized or infer intellectual motives from publication counts. A systematic literature review and approval of the draft protocol are pending.
