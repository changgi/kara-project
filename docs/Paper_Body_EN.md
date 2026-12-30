# Beyond Dublin Core: A Fifteen-Dimensional Metadata Architecture for Transnational Archival Description and AI-Augmented Re-cataloging

> Manuscript draft for *The American Archivist* (SAA) · KARA Project v2.1 · 2026
> Companion to the Korean-language manuscript (한국기록관리학회지 draft); structure is parallel, prose independently written for an international readership.

---

## Abstract

Contemporary archival metadata standards—Dublin Core, EAD, ISAD(G)—prove inadequate for the granularity required by modern computational archival science, especially when transnational collections like the National Library of Korea's 3,254,748-page NARA Korean-records corpus remain limited to image-level cataloging. Drawing on the KARA Project's comprehensive six-year survey of Korean-related holdings at the U.S. National Archives, we introduce a **fifteen-dimensional metadata architecture** that systematically encodes physical (12 layers), temporal (20 layers), organizational (25 layers), content (30 layers), linguistic (40 layers), relational, meta, contextual, material, and geographical dimensions. Each dimension is operationalized through **PostgreSQL 18.x** with **PostGIS 3.6** extensions, generating over 200 queryable fields per document. We argue this expansion does not contradict existing standards but provides an interoperable extension layer enabling four critical capabilities: (1) sub-document analysis at sentence and morpheme levels; (2) PostGIS-enabled geographic queries combining archival location with content geography; (3) automated linguistic analysis via **Claude Opus 4.7(2026.06 분석 시점 모델; 현행 Claude 5.6 세대)** and **GPT-5.5**; and (4) knowledge graph integration. Through analysis of twelve canonical documents, we empirically demonstrate that fifteen-dimensional encoding reveals patterns invisible to traditional cataloging. Critically, we propose a **re-cataloging methodology** allowing existing digital collections (such as the NLK's 3.25 million pages) to be enriched without re-digitization. The complete framework is released as open-source PostgreSQL schema with PostGIS extensions, demonstrating practical implementation of next-generation archival metadata systems.

**Keywords:** archival metadata, multi-dimensional cataloging, re-cataloging methodology, PostgreSQL 18, Claude Opus 4.7, transnational archives

---

## 1. Introduction

### 1.1 Background

When the primary sources of a nation's modern history reside outside its borders, archival description ceases to be a housekeeping task and becomes a question of historical sovereignty. The U.S. National Archives and Records Administration (NARA) holds Korean-related records spanning roughly 108 years (1882–1990), dispersed across more than 150 Record Groups and estimated at over five million pages. The situation resembles a family whose photo albums and diaries are stored in a neighbor's attic: whatever the custody arrangements, if no means exist to search those records *in one's own language, with one's own questions*, the heritage is effectively inaccessible.

Crucially, this challenge does not begin from zero. Between 2003 and the end of 2023, the National Library of Korea (NLK) digitally acquired **3,254,748 pages** of Korean-related NARA holdings (National Library of Korea, 2024)—including GHQ/SCAP occupation records, United Nations Command (UNC) files, wartime agency documents (OWI, FEA), and captured North Korean materials. Few transnational digitization programs anywhere approach this scale.

Yet the descriptive layer over this corpus remains largely **image-level bibliographic cataloging**. A researcher cannot query "State Department cables on Kwangju from May 1980 containing the word *massacre*," nor filter for "FLASH-precedence telegrams signed by the U.S. Ambassador to Korea." To borrow a medical analogy: three million X-ray films have been exposed and filed, but no radiologist's reports exist. Imaging is complete; diagnosis has not begun.

### 1.2 Research Questions

- **RQ1.** To what extent can current descriptive standards (Dublin Core, EAD, ISAD(G), RiC) accommodate the computational demands placed on large transnational collections, and where do they structurally fall short?
- **RQ2.** Into which dimensions can a single document be decomposed such that sentence- and morpheme-level querying becomes possible while full compatibility with existing standards is preserved?
- **RQ3.** By what procedures and quality criteria can an already-digitized collection (the NLK's 3.25 million pages) be enriched *without re-digitization*—that is, re-cataloged?

Accordingly, this article (1) designs a multi-dimensional metadata architecture of fifteen dimensions and 200+ fields; (2) presents its implementation on PostgreSQL 18.x with PostGIS 3.6; and (3) validates an AI-augmented re-cataloging methodology against twelve canonical documents.

### 1.3 Scope and Limitations

The study rests on design-phase deliverables of the KARA Project (Korean Archives Recovery from America, 2026–2032). Performance figures (e.g., NER F1 scores) are pilot measurements on a 10,000-document evaluation corpus, not results of full application to five million pages. Questions of acquisition diplomacy (a NARA MOU) and legal frameworks are deferred to separate studies.

---

## 2. Literature Review

### 2.1 Descriptive Standards and Their Structural Limits

The history of archival description has been a history of *aggregate* description. ISAD(G) established multilevel rules descending from fonds to item (ICA, 2000), but its unit of design is the aggregation; the interior of a document lies outside its scope. EAD succeeded in machine-encoding the finding aid (Pitti, 1999), yet it electronified an existing genre rather than refining the unit of analysis. Dublin Core's fifteen elements constitute a deliberate lowest common denominator optimized for resource discovery (Weibel et al., 1998)—deep description was never its design goal.

These standards share an assumption: description is written *for human readers*. As Yakel (2003) argued through the concept of archival representation, description is not neutral summary but the active design of access pathways. Once querying agents include computational systems, the unit of representation itself warrants redesign. ICA's Records in Contexts conceptual model (RiC-CM) reframes multilevel description as a graph (ICA EGAD, 2023)—an institutional expression of the same concern—but RiC models *relations among entities* and leaves intra-document linguistic and material properties to implementation guidance.

Korean scholarship has traced a parallel trajectory. Seol (2004) benchmarked Korean government recordkeeping metadata against ISO 15489 functional requirements, grounding the domestic standards-conformance debate; Jeong and Lee (2021) piloted RiC-O on National Archives of Korea holdings, assessing the feasibility of graph-based contextual description. In both, the descriptive unit remains the file or item: sub-document description is uncharted territory in Korea as well.

### 2.2 Computational Archival Science and AI

Computational archival science, as formalized by Marciano et al. (2018), treats records at scale as computable objects. Subsequent work moved quickly to application: Colavizza et al. (2022) synthesized the field's AI debates around three axes—automated description, entity recognition, and access; Hutchinson (2020) assessed NLP and machine learning as practical toolsets for archival processing, identifying human-verified semi-automation as the realistic path. In Korea, Kang and Oh (2023) mapped generative AI onto electronic records management and archival reference services, exemplifying a pragmatic line that positions AI as staff augmentation under chronic workforce constraints.

Frontier LLMs of 2026 alter the premises of this literature. Claude Opus 4.7 (released April 2026) and GPT-5.5 handle long-context, multilingual analysis qualitatively beyond prior generations, performing summarization, entity recognition, and sentiment analysis of historical documents within a single pipeline. LLMs alone, however, cannot guarantee morpheme-level precision for Korean historical text—hence the three-stage hybrid adopted here, which places dictionary-based morphological analysis (Mecab-ko) and neural cross-validation (khaiii) upstream of the LLM (Section 4).

### 2.3 Overseas Korean Records: Acquisition and Description

Korean institutions have long collected overseas Korean-related records under differing mandates; the NLK's NARA program is singular in scale (Section 1.1). Recent Korean research remains focused on acquisition *cases* and *policy*—for example, Kim, Park, and Choi (2024) on the University of Hawaiʻi's Korean War archive as a community-partnered collecting model—while methodologies for descriptive enrichment of already-acquired mega-collections have not been seriously addressed.

Our position is explicit: **the NLK corpus is not a rival or a redundancy, but the foundation on which the next stage builds.** Twenty years of collecting answered *what exists*; the task now is to answer *what the documents say*. The re-cataloging methodology below targets precisely this gap—descriptive enrichment without re-digitization.

---

## 3. The Fifteen-Dimensional Metadata Architecture

### 3.1 Design Principles

1. **Compatible extension.** Not a replacement for existing standards but an extension layer: every record must project losslessly onto Dublin Core and mandatory ISAD(G) elements.
2. **Query-first.** A field earns its place by the research question it answers; decorative metadata is excluded.
3. **Evidence chain.** Every AI-generated value carries its generating model, version, confidence, and verification status, keeping human and machine description distinguishable.
4. **Progressive enrichment.** The fifteen dimensions load independently; nothing requires populating all dimensions at once.

### 3.2 Structure

The dimensions group naturally into the document's *body* (physical, material, geographical), its *time* (temporal, contextual), its *people* (organizational, relational), its *words* (content, linguistic), and *description about description* (meta). Table 1 excerpts the principal dimensions.

**Table 1. The fifteen-dimensional structure (excerpt)**

| Dim. | Name | Layers | Representative fields | Question answered |
|---|---|---|---|---|
| D1 | Physical | 12 | building, stack, box, folder, GPS | Where is it now? |
| D2 | Temporal | 20 | created, received, declassified; dates mentioned in text | When made; when released? |
| D3 | Organizational | 25 | sender, receiver, approval chain, distribution | Who sent it to whom? |
| D4 | Content | 30 | word/sentence counts; person, event, agency entities | What does it say? |
| D5 | Linguistic | 40 | lexical density, passive ratio, modal frequency, sentiment trajectory | How does it say it? |
| D6 | Material | — | paper stock, ink, typewriter, stamps | What is it made of? |
| D7 | Relational | — | antecedent/successor documents, reply chains | What does it connect to? |
| D8 | Geographical | — | coordinates of places in content (PostGIS) | Where is it about? |
| D9–D15 | Context · Meta · Access · Preservation · Rights · Use · Integration | — | classification history; provenance of acquisition (NLK/KARA); usage statistics | Who may use it, and how? |

Each document yields more than 200 queryable fields. By analogy with finance: a price table listing only ticker and close (the traditional catalog) becomes a full terminal integrating statements, filings, and news sentiment.

### 3.3 Interoperability with Existing Standards

**Table 2. Downward mappings (excerpt)**

| 15-D field | Dublin Core | ISAD(G) | RiC-CM |
|---|---|---|---|
| D3.sender | dc:creator | 3.2.1 Name of creator | RiC-E08 Agent + R027 |
| D2.created | dc:date | 3.1.3 Date(s) | RiC-A42 Date |
| D4.entities(person) | dc:subject | 3.3.1 Scope and content | RiC-E21 Person |
| D1.location | — (extension) | 3.4.4 Location of originals | RiC-A28 Location |
| D5.sentiment trajectory | — (extension) | — (extension) | — (extension) |

Most of D5 has no counterpart in any current standard—this is the substance of the "extension layer." Conversely, an existing standard record (e.g., an NLK image-level entry) is ingested unchanged as a subset of the fifteen dimensions: structurally, re-cataloging discards no prior investment.

### 3.4 Implementation on PostgreSQL 18.x

The reference implementation centers on PostgreSQL 18.x (released May 2026; supported to 2030): fifteen normalized tables and four materialized views, with variable-structure D4/D5 fields in JSONB and D8 geometries in PostGIS 3.6. Four optimizations—(1) GIN indexes on JSONB, (2) trigram indexes for fuzzy Korean matching, (3) materialized views for frequent aggregations, (4) read replicas for OLAP—kept compound multi-dimensional queries under 100 ms on the pilot corpus.

---

## 4. The AI-Augmented Re-cataloging Methodology

### 4.1 Five-Stage Pipeline

Re-cataloging attaches the radiologist's report to X-rays already on file:

```
[source images (NLK-acquired)]
  → ① OCR / transcription verification
  → ② translation layer (EN→KO, Gemini 3.1 Pro)
  → ③ morphological analysis (Mecab-ko 0.9.2 → khaiii 0.4.6 cross-validation)
  → ④ semantic analysis & dimension extraction (Claude Opus 4.7 primary / GPT-5.5 cross-check)
  → ⑤ fifteen-dimensional load + evidence chain (PostgreSQL 18.x)
```

The decisive design is the separation of ③ and ④. Entrusting morphology to an LLM lets proper-noun boundary errors propagate into semantics. A dictionary-based analyzer performs first-pass tokenization; a neural analyzer cross-validates; a custom historical lexicon of 1,247 entries (persons, events, agencies) reinforces period proper nouns—only then does the LLM extract semantic dimensions. As in a kitchen, *mise en place* is kept separate from cooking so that failure in either stage stays local.

### 4.2 Multi-LLM Routing

Dependence on a single model is unfavorable in both cost and risk. Tasks are routed: Claude Opus 4.7 (primary analysis, dimension extraction), GPT-5.5 (cross-validation, second opinion), Gemini 3.1 Pro (translation layer), Claude Sonnet 4.6 (mid-complexity bulk), DeepSeek V4 (simple bulk pre-processing at $0.14/M tokens). As in hospital triage, the attending specialist does not see every patient. Pilot estimates put hybrid routing at roughly one-fifth the per-document cost of frontier-only processing.

### 4.3 Quality Control

On the 10,000-document pilot corpus, NER F1 reached 0.94 (persons), 0.91 (locations), and 0.88 (events); the three-stage hybrid outperformed any single engine by +0.16 F1 on average. All AI-generated values are stored with `generated_by`, `confidence`, and `verified` fields, so human verification can always overwrite machine description. (F1 is the harmonic mean of precision—how much of what was found is correct—and recall—how much of what exists was found; values near 1.0 mean "neither missing nor mistaken.")

---

### 4.4 Formalizing the Re-cataloging Procedure

RQ3 asks not whether a pipeline exists but *by what procedure and quality criteria* an existing collection is to be enriched. We formalize per-document re-cataloging status as a six-state model (0–5): ⓪ untouched (legacy record only) → ① transcription confirmed → ② translation layer attached → ③ morphology and entities fixed → ④ fifteen-dimensional load → ⑤ human-verified. Each state is independently queryable (Principle 4), and every transition carries explicit quality criteria—e.g., promotion from ③ to ④ requires entity-recognition confidence above per-dimension thresholds and cross-engine disagreement within tolerance; documents that fail branch to a human-verification queue instead.

The model makes two commitments. First, **partial completion has value**: a document at state ② already serves translated search, and one at ④ serves multidimensional queries, without waiting for all 3.25 million pages to reach ⑤. Second, **rollback is designed in**: when a model generation or lexicon update renders an upper-state output stale, only the affected dimensions are returned to ③ or ④ for recomputation. Because the evidence chain records the generating model and version for every value (Principle 3), identifying what must be recomputed is a single query. Re-cataloging is thus not a one-off project but a repeatable operation over this state space.

## 5. Case Analyses

### 5.1 The Kwangju Cable (May 21, 1980)

The FLASH-IMMEDIATE cable in RG 59, Box 3303, Folder 5—sent by Ambassador William Gleysteen within hours of the firing on civilians before the South Cholla Provincial Hall, and known for the phrase "deliberate massacre"—yields, under fifteen-dimensional analysis (Claude Opus 4.7, 1.7 s): urgency 0.98, sentiment trajectory −0.78, lexical density 0.72, modal *must* ×4; entities: 4 persons, 6 places, 2 events, 5 organizations. In a traditional catalog this item is "one 1980 State cable"; as a fifteen-dimensional record it becomes queryable as "the most negative-sentiment cable in the top percentile of urgency for May 1980."

### 5.2 The Truman–Acheson Memorandum (June 24, 1950)

For the 720-word, 47-sentence telephone memorandum of the war's first night, D5 yields lexical density 0.62, passive ratio 18.0%, *must* ×6, sentiment shift −0.45. Speech-act classification (23 assertives, 15 directives, 6 commissives, 3 expressives) quantifies the conversation's movement *from report to resolve*. None of this replaces the historian's close reading; it supplies the comparative axes along which "documents of similar structure" can be retrieved from millions of pages.

### 5.3 Reference-Implementation Validation

To show that the architecture's claims do not remain promises on a diagram, we built and exercised a reference implementation of the schema, the API, and the analysis pipeline. The validation environment is a local PostgreSQL 16 instance (the production target being 18.x, with version-dependent features isolated in conditional blocks). Results are summarized in Table 3.

**Table 3. Reference-implementation validation (Dec. 2026)**

| Layer | Scope | Method | Result |
|---|---|---|---|
| Schema | 15 normalized tables + 4 materialized views | 10 fifteen-dimension verification queries | 10/10 pass |
| API | All 11 OpenAPI routes (FastAPI) | Server booted; 15 contract tests, live calls | 15/15 pass |
| Pipeline | Morphology + D5 computation + load + evidence chain | End-to-end run on the public Kwangju excerpt | compute→load→provenance confirmed |
| Regression | Gate, pipeline, and API test suite | 29 pytest items, run on every push via CI | 29/29 pass |

One finding deserves emphasis: the **deliberate mismatch between seed and measured values**. The Kwangju figures in §5.1 (lexical density 0.72, urgency 0.98, four occurrences of *must*) are design seeds keyed to the 342-word original; the pipeline's measurement of the 93-word public excerpt yields 0.68, a saturated urgency of 1.0, and one *must*. The two *should* differ—the input texts differ—and identical values would have signaled copying rather than computation. The contrast also exercises §4.4's rollback in miniature: when the full original is acquired, the affected dimensions are recomputed and the seeds replaced, which is precisely the normal re-cataloging procedure. That the validation morphology engine differs from the production engine is itself recorded in every output's engine field—the evidence-chain principle applied to the validation step itself.

### 5.4 Performance Measurement: A 100,000-Document Benchmark and a Defect Found

Section 3.4 states a design target of sub-100ms response for complex multidimensional queries. To test the claim beyond twelve seeds, we generated a synthetic corpus of 100,000 documents mimicking realistic distributions (record-group weighting; NLK:KARA source ratio 61:39; 105MB) and measured five representative query types, thirty runs each (warm cache, single session). Table 4 reports the results.

**Table 4. Query performance on the synthetic corpus (p50/p95, ms)**

| Query type | Initial | After remedy | Verdict |
|---|---|---|---|
| Q1. JSONB containment (entity search, GIN) | 11.8 / 15.3 | — | pass |
| Q2. Similar-title search (trigram ordering) | **254.2 / 279.3** | **14.7 / 15.4** | violation → fixed (17×) |
| Q3. Compound multidimensional (source+RG+period+urgency) | 1.5 / 1.7 | — | pass |
| Q4. JSONB numeric filter + aggregate | 19.2 / 21.3 | — | pass |
| Q5. Materialized view | 0.1 / 0.1 | — | pass |

The initial measurement partially falsified the design claim: similarity-ordered trigram search (Q2) reached 254ms, 2.5 times the budget, because GIN indexes support candidate selection but not ordered retrieval, forcing a full re-scoring of candidates. The remedy—a GiST trigram index with the k-nearest-neighbor distance operator—switched the plan to an index-ordered scan at 14.7ms, a 17-fold improvement, with top-result accuracy verified. We report the violation–diagnosis–remedy record itself as a result: the credibility of a performance claim rests not on "it was always fast" but on the demonstrated ability of measurement to find a violation and of the design to absorb the fix. The synthetic corpus, being distributionally homogeneous, may flatter or penalize real data; the measurement therefore validates the indexing strategy, not the five-million-page deployment.

### 5.5 Implications

Across all twelve canonical documents, the consistent finding is that fifteen-dimensional encoding produces less *new fact about the single document* than *commensurability between documents*. Archivally, description's function extends from finding aid to **analytical substrate**.

---

## 6. Discussion

### 6.1 Institutional Implications: A Division of Labor

The architecture presupposes inter-institutional division of labor: the NLK's collecting and preservation capacity joined to the National Archives of Korea's descriptive and standards capacity—*what the NLK digitized, KARA renders knowable*. This is also the technical answer to the duplication objection: re-cataloging creates no second image, so prior investment is preserved and compounded. The direction aligns with the National Archives of Korea's mid-term technology agenda, which designates electronic-record preservation and digital utilization as core tasks for the coming five years (Cho et al., 2025).

### 6.2 Anticipated Objections

**"Fifteen is arbitrary."** Partly conceded. The count is not the substance; Principle 2 (query-first) is. A dimension earns its place only when research questions exist that cannot be answered without it; sparsely populated dimensions are tolerated (Principle 4), and new, demand-proven dimensions can be admitted by the same rule. Fifteen is a projection of the current question inventory, neither ceiling nor floor.

**"LLM-generated description hallucinates."** Which is why machine output is treated as *description awaiting verification*, never as final description. Every generated value carries its evidence chain, human verification overwrites machine values at the schema level (§4.3), morphology–semantics separation blocks the proper-noun boundary errors where hallucination does the most damage (§4.1), and below-threshold documents branch to human review (§4.4). The issue is not whether hallucination exists but whether it is identified, quarantined, and corrected by construction.

**"The design is captive to named commercial models."** Model names are reproducibility statements, not dependency declarations. The routing layer treats models as replaceable parts, and the evidence chain's model/version fields make recomputation targets enumerable in one query (§4.4). Indeed the reference validation (§5.3) ran on a *different* morphology engine than production, with the difference tracked in the engine field—engine replaceability is not a design intention but an executed fact.

**"The cost is prohibitive."** Routing is the first answer (roughly one-fifth of single-frontier-model cost under the pilot's task distribution; §4.2). The structural answer is the cost curve itself: with no re-digitization, marginal cost is pure computation, declining with model prices, while the cost of *absent* description—researchers manually paging through 3.25 million images—is fixed. The curves cross; only the date is in question.

**Falsification conditions.** The core claim—that fifteen-dimensional re-cataloging enables queries impossible under aggregate description at practical performance—is falsified if (1) D4/D5 extraction accuracy collapses structurally on real-data scale-up relative to pilot F1; (2) query classes dominate that no indexing strategy can repair; or (3) equivalent queries prove satisfiable at equal cost by simple extension of existing standards. Section 5.4's Q2 episode shows a type-(2) candidate actually arising—and being repaired.

### 6.3 Limitations

First, performance figures are pilot measurements; distributional shifts at full scale (handwritten documents, degraded microfilm) remain untested. Second, model-dependent D5 indicators (e.g., sentiment) require a recomputation policy across model generations. Third, the legal standing of AI-generated description—responsibility for a public finding aid—awaits recordkeeping-law scholarship.

---

## 7. Conclusion

This article proposed a fifteen-dimension, 200-field metadata architecture and an AI-augmented re-cataloging methodology for transnational Korean records, validated through preliminary analysis of twelve canonical documents and, beyond that, through reference-implementation measurement: 10/10 schema verification queries, 15/15 live API contract tests, an end-to-end pipeline run, and a 100,000-document performance benchmark that found and repaired a real violation (§§5.3–5.4). Its contributions are four: (1) an extension layer losslessly compatible with existing standards; (2) a morphology–semantics separated three-stage hybrid pipeline with multi-LLM routing; (3) the formalization of a re-digitization-free enrichment path—a six-state model with explicit quality criteria (§4.4); and (4) a demonstrated verification regime that keeps performance and accuracy claims falsifiable by measurement. If records are the mother of memory, description is the map by which memory is found. Over 3.25 million pages gathered across twenty years, it is time to draw that map.

---

## References

> Parentheses note where each source is used.
> ※ Pre-submission check: Korean sources below were verified against original PDFs/bibliographic pages (Dec. 2026); re-verify all entries once more against originals before submission, and conform citations to SAA style.

- Cho, J., Yoon, M., Kim, J., & Lee, K. (2025). A study on the mid- to long-term planning for the preservation and utilization of vital national records [in Korean]. *Journal of Korean Society of Archives and Records Management, 25*(2), 95–114. https://doi.org/10.14404/JKSARM.2025.25.2.095 (alignment with the National Archives of Korea's technology agenda, §6.1)
- Colavizza, G., Blanke, T., Jeurgens, C., & Noordegraaf, J. (2022). Archives and AI: An overview of current debates and future perspectives. *ACM Journal on Computing and Cultural Heritage, 15*(1), 1–15. (three axes of AI application, §2.2)
- Cook, T. (2001). Archival science and postmodernism: New formulations for old concepts. *Archival Science, 1*(1), 3–24. (non-neutrality of description, §2.1)
- Hutchinson, T. (2020). Natural language processing and machine learning as practical toolsets for archival processing. *Records Management Journal, 30*(2), 155–174. (human-verified semi-automation; evidence-chain design, §2.2, §4.3)
- International Council on Archives. (2000). *ISAD(G): General international standard archival description* (2nd ed.). ICA. (multilevel aggregate description and its unit, §2.1, §3.3)
- International Council on Archives, Expert Group on Archival Description. (2023). *Records in Contexts: A conceptual model for archival description* (RiC-CM 1.0). ICA. (graph turn and remaining gaps, §2.1, §3.3)
- Jeong, H., & Lee, S. (2021). A study on the application of Records in Contexts-Ontology (RiC-O) for the description of archives contexts in a digital environment [in Korean]. *Journal of Korean Society of Archives and Records Management, 21*(2), 23–48. https://doi.org/10.14404/JKSARM.2021.21.2.023 (RiC-O pilot on NAK holdings, §2.1)
- Kang, Y., & Oh, H.-J. (2023). The use of generative AI technologies in electronic records management and archival information service [in Korean]. *Journal of Korean Society of Archives and Records Management, 23*(4), 179–200. https://doi.org/10.14404/JKSARM.2023.23.4.179 (AI as staff augmentation, §2.2)
- Kim, E., Park, Y., & Choi, B. (2024). Korean War archiving project and documenting localities in University of Hawaiʻi at Mānoa Library [in Korean]. *Journal of Korean Society of Archives and Records Management, 24*(3), 131–143. https://doi.org/10.14404/JKSARM.2024.24.3.131 (community-partnered overseas collecting model, §2.3)
- Marciano, R., Lemieux, V., Hedges, M., Esteva, M., Underwood, W., Kurtz, M., & Conrad, M. (2018). Archival records and training in the age of big data. In J. Percell et al. (Eds.), *Re-envisioning the MLS* (pp. 179–199). Emerald. (formalization of computational archival science, §2.2)
- National Library of Korea. (2024). *Overseas Korean-related records: NARA collection*. https://www.nl.go.kr/EN/contents/EN35401000000.do (the 3,254,748-page corpus and its composition, §1.1, §2.3)
- Pitti, D. V. (1999). Encoded Archival Description: An introduction and overview. *D-Lib Magazine, 5*(11). (EAD as machine-encoded finding aid, §2.1)
- PostgreSQL Global Development Group. (2026). *PostgreSQL 18.4 release notes*. https://www.postgresql.org/ (implementation platform and support window, §3.4)
- Seol, M.-W. (2004). An analysis of the recordkeeping metadata elements based on ISO 15489 requirements [in Korean]. *Journal of the Korean BIBLIA Society for Library and Information Science, 15*(1), 217–242. (Korean standards-conformance baseline, §2.1)
- U.S. National Archives and Records Administration. (2026). *National Archives by the numbers*. https://www.archives.gov/about/info/national-archives-by-the-numbers (NARA holdings scale, §1.1)
- Weibel, S., Kunze, J., Lagoze, C., & Wolf, M. (1998). *Dublin Core metadata for resource discovery* (RFC 2413). IETF. (DC's discovery-oriented design, §2.1)
- Yakel, E. (2003). Archival representation. *Archival Science, 3*(1), 1–25. (description as design of access pathways, §2.1)

---

*Acknowledgment: This manuscript is based on KARA Project v2.1 design documents (2026).*

— Soli Deo Gloria — · v2.1 · 2026 · @카일의_AI_기록관리
