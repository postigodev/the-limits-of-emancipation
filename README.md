# The Limits of Emancipation

An exploratory computational study of the representation and integration of animal-related questions in selected contemporary Marxist and socialist scholarly venues.

## Status

Phase 0 — feasibility. No empirical conclusions have been reached. The venue sample and questions are provisional, and do not represent all socialist thought.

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

## Starting literature

- Leese, E. A. (2026). The Political Left and the Overlooked Power of Veganism. https://doi.org/10.14453/asj.1641
- Dickstein et al. Veganism as Left Praxis. https://doi.org/10.1080/10455752.2020.1837895

The study tests descriptive claims; it does not assume that animal liberation is marginalized or infer intellectual motives from publication counts. A systematic literature review and a formal protocol are pending.
