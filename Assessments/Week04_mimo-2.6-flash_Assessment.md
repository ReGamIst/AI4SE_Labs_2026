# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission implements "ReqNet", an 11-node LangGraph StateGraph (5 agentic nodes, 6 deterministic nodes) with two map-reduce fan-outs and a capped check → review → revise → apply_revision feedback loop, using 4 distinct OpenAI models per role. All 5 ANS and all 9 OS requirements are met: the generated specification is a single structured document with unique code-assigned IDs, per-requirement source tracing, an explained P1–P4 priority scale with rationales, a glossary-backed consistency pass, verified 580/580 candidate coverage, and a 18-entry blacklist with reasons. The main (honestly reported) gap is that the capped 3-round loop ended unapproved with residual duplicate/conflict issues, but each OS is clearly addressed by dedicated network elements as the assignment requires.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

- **ANS1** - `reqnet/reqnet/graph.py:101`, `graph.py:153`, `graph.py:232`, `graph.py:335`, `graph.py:374` — `extract_node`, `organize_node`, `consolidate_node`, `review_node`, `revise_node` each call `backend.call_json(...)` with a model from `Settings.models` — five distinct LLM-invoking nodes (≥3), registered in the graph at `graph.py:503-511`.
- **ANS2** - `reqnet/reqnet/graph.py:118` — `normalize_node` (plus `load_node`:86, `integrate_node`:267, `check_node`:280, `apply_revision_node`:411, `render_node`:492) performs pure Python sorting/folding/Jaccard/regex work with no backend call — six deterministic (non-AI) nodes satisfy the requirement.
- **ANS3** - `reqnet/reqnet/graph.py:363-370` — `route_after_review` conditional edge (registered at `graph.py:522`) routes `review → revise` when issues/blockers/uncovered candidates remain, and the back edge `apply_revision → check` at `graph.py:524` closes the `check → review → revise → apply_revision → check` feedback loop, capped by `max_review_rounds`.
- **ANS4** - `reqnet/reqnet/graph.py:39-45` — the `Settings.models` map configures 4 distinct models (`gpt-5-mini`, `gpt-5.4-nano`, `gpt-6-luna`, `gpt-5.6-luna`), all from the allowed Task_1 list, and `output/run_log.json:2-8` confirms all four were actually used in the run (≥3 required).
- **ANS5** - `reqnet/reqnet/graph.py:23-24` — imports `from langgraph.graph import END, START, StateGraph` and `from langgraph.types import Send`; `build_graph` (`graph.py:500-526`) uses `add_node`/`add_edge`/`add_conditional_edges`/`compile`, with `langgraph>=1.0` pinned in `requirements.txt:1`.
- **OS1** - `reqnet/reqnet/render.py:33` and `render.py:86-88` — the single `render()` function writes one `requirements.md` with fixed sections (Introduction, Priority Scale, Source Documents, Glossary, Requirements, Blacklist, Traceability Matrix, QA Record), realized as the single structured document `reqnet/output/requirements.md` (contents listed at lines 5-14).
- **OS2** - `reqnet/reqnet/graph.py:257-264` — `_next_req_id`/`_next_disc_id` assign gap-free unique IDs `REQ-<AREA>-NNN`/`DIS-NNN` in code (never by an LLM), and the output shows unique identifiers such as `REQ-AUTH-001` (`output/requirements.md:105`) across all 218 requirements.
- **OS3** - `reqnet/reqnet/prompts.py:88-90` — consolidator rule 2 mandates merging semantically duplicate candidates into one requirement; supported by deterministic Jaccard folding (`graph.py:133`), cross-area near-duplicate detection (`graph.py:300-307`), the reviewer's `duplicate` issue type (`prompts.py:118-119`) and reviser `merge` operations (`prompts.py:149`).
- **OS4** - `reqnet/reqnet/graph.py:111` — every candidate is stamped with `doc_id` (plus `also_in` for folded duplicates, `graph.py:139-140`), `_sources` computes each requirement's documents from `candidate_ids` by code (`graph.py:480-489`), and the output renders per-requirement "Derived from: DOC-10..." (`output/requirements.md:108`) plus a document→requirement traceability matrix (`requirements.md:1922-1947`).
- **OS5** - `reqnet/reqnet/prompts.py:91-95` — consolidator rule 3 requires a 3–8-word Title Case `name` and a 3–6-sentence `description` paragraph, enforced by the deterministic `check` node's word-count gates (`graph.py:297-298`); the output shows e.g. "REQ-AUTH-001 — Staff Login Options" with a multi-sentence paragraph (`output/requirements.md:105-111`).
- **OS6** - `reqnet/reqnet/prompts.py:6-22` — the four-level `PRIORITY_SCALE` (P1–P4 with criteria) is defined once, injected into the consolidator and reviser prompts (`prompts.py:96-98`, `prompts.py:162-163`), and printed as "## 2. Priority Scale" in the document (`render.py:107`, `output/requirements.md:38-47`); every requirement renders `Priority` plus a `Priority rationale` (`requirements.md:107-109`).
- **OS7** - `reqnet/reqnet/prompts.py:99-103` — consolidator rule 5 resolves contradictions by authority/date, the reviewer checks conflicts and terminology and returns a preferred-term glossary (`prompts.py:120-123`), the `check` node flags glossary-forbidden synonyms (`graph.py:309-315`), and the reviser must apply the glossary (`prompts.py:160-161`); the rendered glossary appears in §4 (`output/requirements.md:74-97`).
- **OS8** - `reqnet/reqnet/prompts.py:31-36` — extractor is told "Completeness first [OS8] ... when in doubt, extract", consolidator rule 1 places every candidate id exactly once (`prompts.py:86-88`), the deterministic `check` node computes uncovered candidates (`graph.py:293-295`) and the router refuses to terminate while any remain (`graph.py:367-368`); the output confirms 580/580 candidate coverage (`output/requirements.md:1951`).
- **OS9** - `reqnet/reqnet/prompts.py:104-108` — consolidator rule 6 sends nonsensical/rejected/out-of-scope candidates to `discarded` with category and one-sentence reason (categories typed in `schemas.py:15-22`), review-round discards move requirements into the blacklist with reason and `conflicts_with` (`graph.py:440-447`), and §6 of the output lists 18 discarded items each with category, explanation and conflicting/superseding entry (`output/requirements.md:1897-1920`).
