# Content coding codebook

Version: 0.1 | 2026-12-14 | Draft

## Unit and evidence

Code each eligible article once per variable, independently of venue. Primary evidence: title and abstract, with full text only in a separately identified validation/enrichment stage. Record text source, evidence location, coder ID, confidence and rationale. Do not infer content from author identity, journal, citations or OpenAlex topics. Missing evidence is unknown, not absence.

Substantive treatment means the subject is an explicit object of analysis, central argument, or developed theoretical connection, rather than a passing mention or metaphor. A detectable absence refers only to available text, not necessarily the full article.

## Shared topic labels (multi-label)

Each topic: present / not detected / uncertain / insufficient text. Apply identical substantive-treatment rules across topics.

| Topic | Positive criterion | Exclusion examples |
| --- | --- | --- |
| Animal liberation/exploitation | Nonhuman animal use, domination, moral standing, rights, liberation or species hierarchy explicitly analyzed | Animal metaphors; mere livestock output statistics |
| Gender | Gendered domination, gender inequality, feminism or patriarchy analyzed | Gender mentioned only demographically |
| Racial domination | Racism, racialization, racial hierarchy or racial capitalism analyzed | Racial labels without substantive analysis |
| Ecological justice | Ecological crisis, environmental harm, human-nature relations or environmental justice analyzed | Nature used only metaphorically |
| Colonialism/imperialism | Colonial, imperial or decolonial relations analyzed | Country names alone |
| Class/labor | Class relations, labor exploitation or class struggle analyzed | Employment descriptors alone |

Animal-related broad flag: any substantive treatment of nonhuman animals, including purely ecological or economic treatment. This is a screening denominator, not synonymous with animal liberation. Generic "species-being," "human animal," "capital," "nature," and "nonhuman" require context; do not automatically code them as animal-related.

## Animal-specific framing (only for broad animal-related articles)

Multi-label: yes / no / uncertain / insufficient text, with evidence.

- Instrumental/economic: animals treated as inputs, property, productive resources or economic units.
- Ecological: animals or animal production analyzed in ecological processes or environmental consequences.
- Animal interests: explicit recognition of animals' welfare, suffering, agency, autonomy, interests or flourishing as relevant in their own right.
- Structural domination: social institutions or production relations analyzed as imposing systematic domination on nonhuman animals.
- Programmatic transformation: proposals to change human-animal relations or animal production; record direction (welfare reform, reduction/substitution, abolition, other, ambiguous).

Instrumental or ecological framing does not imply rejection of animal interests; labels can coexist. H3's "human-centered without explicit animal interests" is a derived indicator requiring an explicit human-centered instrumental or ecological framing and adequate evidence to code animal interests as not detected.

## Veganism-specific evaluation

Record only when veganism or a clearly equivalent practice is explicitly discussed. Separate axes:
- Ethical rationale: endorses / rejects / mixed / not engaged / unclear.
- Individual consumer strategy: endorses / critiques / mixed / not engaged / unclear.
- Collective or structural strategy: endorses / critiques / mixed / not engaged / unclear.
- Reasons explicitly stated (multi-label): feasibility, nutrition, class/access, cultural context, consumerism, political efficacy, animal ethics, ecology, other.
- No inferred motives. Quoted positions are distinct from author's position. Critical descriptions of arguments are not endorsement.

## Synthetic calibration examples (not corpus findings)

"Livestock emissions undermine ecological sustainability": ecological justice and broad animal flag if substantively discussed; ecological framing; animal interests not detected.
"Animal reproduction is controlled through capitalist production, harming animals' own interests": animal exploitation, structural domination and animal interests.
"Consumer boycotts cannot abolish animal exploitation, but collective production reform could": animal exploitation, individual strategy critique, structural strategy endorsement; ethical stance coded only if explicit.
"The proletariat is treated like cattle": animal metaphor alone, no animal-related label.

## Calibration and reliability

Use an initial calibration set of about 30 articles spanning venues, candidate positives, ambiguous cases and apparent negatives; revise definitions with a dated log. Exclude calibration articles from held-out evaluation.
Draw a reproducible probability sample for prevalence/error estimation, stratified by venue and text availability, and a separate enriched positive/ambiguous sample for rare-label validation. Do not estimate population prevalence from the enriched sample without appropriate sampling weights.
Aim for independent double coding of the evaluation set, blinded to machine predictions and journal where feasible. Record raw agreement, positive agreement and label-wise Cohen's kappa (when estimable); disagreements adjudicated after independent coding. If only one coder is available, report that limitation and use delayed blinded recoding as an intra-coder check, not inter-rater reliability.
Freeze codebook before held-out evaluation; record any changes and use a new held-out set if needed.
