# Analysis plan

Version: 0.1 | 2026-12-14 | Draft; post-pilot exploratory protocol

## Sequence and decision gates

1. Verify snapshot integrity and publisher coverage; freeze corpus eligibility and provenance.
2. Document literature search and venue rationale; review questions and codebook.
3. Calibrate coding; define candidate retrieval rules and split validation samples before training/tuning.
4. Evaluate detection and coding; freeze classifier, thresholds, random seeds, analysis scripts and dataset version before main estimates.
5. Produce thematic and citation analyses with sensitivity checks; report limitations and deviations.

The initial snapshot has already been explored. Do not call this a preregistration or independent confirmation. Prior pilot keyword and citation counts are exploratory and must be recomputed with versioned code before reporting.

## Thematic analysis

Primary estimand: detected substantive topic prevalence in eligible articles with title and usable abstract, by venue and period, using validated coding or calibrated classification. Report numerator, denominator and text availability for each. Show title-only results separately, including all eligible records where titles exist; do not combine title-only negatives with abstract-supported negatives without sensitivity analysis.

Use multi-label topic detection. Begin with transparent dictionary/regex retrieval plus manual contextual coding. Evaluate a semantic classifier only if it demonstrably improves detection. Separate calibration, training and held-out evaluation. Check false positives, false negatives, label-specific precision/recall and uncertainty; report sample sizes. A provisional target of precision and recall >=0.80 for the animal-liberation label is a practical automation gate, not evidence of validity by itself. If uncertainty is wide or there are too few positives, use manual screening/coding or report that automatic prevalence estimation is not defensible. Apply comparable evaluation to comparator topics.

Use a seeded stratified probability sample (initial target 200 eligible articles, allocation and weights documented before labels are inspected), plus an enriched candidate-positive sample for rare labels. Increase validation if precision/recall are not estimable; record all deviations. For a small candidate set, manually review every flagged animal-related article and audit randomly sampled unflagged records. Distinguish sample-based prevalence estimates from classifier-predicted census counts.

For each topic and journal report detected prevalence, absolute percentage-point contrasts, and counts. For H1 compare animal liberation with gender, racial domination and ecological justice separately, with class and colonialism as context. Provide pooled article-weighted and equal-venue summaries, not a claim of random venue sampling. For RQ2 display annual rates and prespecified periods 2015–2018, 2019–2022, 2023–2025; disclose small cells. For H3 use the classifiable broad-animal subset and report co-occurring frames and denominators.

Missingness: show rates by venue/year; compare complete-case, title-only and enriched-abstract estimates, as well as worst-case bounds assigning unknown cases to negative versus positive. Do not claim missingness is random. Include analyses with and without Science & Society and with issue-year dating where available. Sampling uncertainty applies to sampled human coding, not a fictional random sample of journals. If using weighted sampling intervals, account for design; classifier error and missingness are separate uncertainty sources. Emphasize effect sizes and uncertainty over significance tests.

## Citation analysis

Directed edges from citing work to cited work via OpenAlex referenced_works; deduplicate within citing-work/cited-work pairs. Retain publication years and all source IDs. Record future-dated references and unresolved IDs for review.

Stage A: induced article-to-article network within the eligible pilot. Report matrix of directed edge counts, within-venue and between-venue edges, share of articles with nonempty indexed references, and cross-venue edges per 1,000 indexed outgoing references. Show raw denominators and citation opportunities by year. Zero indexed edges is not evidence of zero actual citations. The specialized journal is not synonymous with animal-liberation scholarship.

Stage B: expand cited-work metadata beyond the five venues (including books where indexed). Build independently defined topic-labeled target pools for animal liberation and comparison themes using documented searches and seed expansion, not merely citations already observed from generalist journals. Audit discoverability and metadata coverage. Compare incoming citations from eligible generalist articles to target works available before citing year; match or stratify by target year, document type and other justified visibility proxies. Report both target-level received counts and share of citing papers reaching each topic, with pool sizes, unmatched works and indexed-reference denominators. If valid benchmark construction is not feasible, report descriptive integration only and leave H2 unresolved. No inference about intentional avoidance.

Sensitivity: exclude 2025 or low-reference-coverage strata, vary eligibility boundaries, separate books/articles, distinguish unknown referenced-work metadata, and assess dependence on individual journals. Community detection and centralities are optional exploratory additions, not publication requirements.

## Reporting and reproducibility

Minimum release: versioned code, documented corpus audit and eligibility, validated thematic analysis with denominators/limitations, citation matrix with transparent boundaries, and technical report. Advanced NLP, full-text discourse and expanded networks may be deferred if evidence or time is insufficient. Report null and contrary findings. Any causal explanation or ethical argument must be clearly separated from measured patterns.

Record software versions, seed values, input/output hashes, dates, decisions and deviations. Never expose credentials or redistribute third-party text without checking rights. Report prior data exposure and AI assistance accurately. Literature search, publisher validation, coder availability and final feasibility decision remain pending.
