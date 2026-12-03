# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: ReqNet is a LangGraph `StateGraph` with 5 agentic (LLM-invoking) nodes and 6 deterministic nodes, two map-reduce fan-outs, and a graph-level review → revise feedback loop, using 4 distinct OpenAI models. All five ANS network specs (3+ agentic nodes, 1+ deterministic node, 1 feedback loop, 3+ distinct models, LangGraph) and all nine OS output specs (single structured document, unique IDs, no semantic duplicates, source tracing, name + paragraph, prioritized scale, consistency/conflict handling, completeness, blacklist) are addressed by the code, prompts, or rendered output. The design's strongest aspects are the schema-validated structured outputs, code-owned IDs and tracing, the deterministic `check` gate that prevents untraceable/uncovered items from being approved, and the coverage reported in §8. The only notable gap is that the offline mock run is not a valid spec itself by design, but the real run produced 218 requirements with full traceability, and every requirement is addressed by a network element as the assignment permits.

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

**ANS1** - `reqnet/graph.py:101-114` (`extract_node`, calls `backend.call_json(s.models["extractor"], ...)`) — plus `organize_node` (`graph.py:153-202`, taxonomy+assign calls), `consolidate_node` (`graph.py:232-253`), `review_node` (`graph.py:335-360`), and `revise_node` (`graph.py:374-407`) all invoke an LLM via `call_json`; there are 5 distinct agentic nodes, exceeding the 3-node minimum.

**ANS2** - `reqnet/graph.py:10-11` (module docstring explicitly lists the deterministic nodes) and `load_node`/`normalize_node`/`check_node`/`apply_revision_node`/`render_node`/`integrate_node` (e.g. `graph.py:86`, `118`, `280`, `411`, `492`); they perform file IO, JSON/regex folding, coverage/tracing quality-gate computation, and rendering with no LLM call.

**ANS3** - `route_after_review` (`reqnet/graph.py:363-370`) is the conditional checker that routes to `revise` when blocking issues or uncovered candidates remain; `add_conditional_edges("review", route_after_review, ...)` registers the conditional edge (`graph.py:522`); the back edge `add_edge("apply_revision", "check")` closes the loop back to the checker (`graph.py:524`), forming check → review → revise → apply_revision → check.

**ANS4** - `Settings.models` (`reqnet/graph.py:39-45`) defines four distinct model identifiers — `gpt-5-mini` (extractor), `gpt-5.4-nano` (organizer), `gpt-6-luna` (consolidator/reviser), `gpt-5.6-luna` (reviewer) — all of which are members of the allowed list in `Task_1.md`; `run.py:51-52` even warns if fewer than 3 distinct models are configured.

**ANS5** - `reqnet/graph.py:23` imports `END, START, StateGraph` from `langgraph.graph` and `langgraph.types.Send` (`graph.py:24`); the graph is built with `StateGraph(State)` (`graph.py:501`), nodes/edges added via `add_node`/`add_edge`/`add_conditional_edges`, and finalized with `g.compile()` (`graph.py:526`).

**OS1** - `render` (`reqnet/render.py:33`) builds one Markdown document with fixed sections (§1 Introduction … §8 QA Record) and writes a single `requirements.md` (`render.py:187`), plus the same content as `requirements.json` (`render.py:188`); the single renderer and single output file satisfy the spec.

**OS2** - Unique, code-assigned IDs `REQ-<AREA>-<NNN>` (`render.py:46`) and `DIS-<NNN>` (`render.py:51`) produced by `_next_req_id`/`_next_disc_id` (`reqnet/graph.py:257-264`), renumbered gap-free at render time with text references rewritten via `id_re` (`render.py:55-58`); LLMs only reference IDs they were given.

**OS3** - Near-duplicate handling spans `normalize_node` (folds verbatim/Jaccard ≥ 0.9 dupes, `graph.py:118-149`), the organizer prompt "Semantically similar candidates MUST land in the same area" (`reqnet/prompts.py:66-67`), the consolidator "Deduplicate [OS3]" (`prompts.py:88-90`), the cross-area `check` near-duplicate pairs (`graph.py:300-307`), the reviewer `duplicate [OS3]` issue type (`prompts.py:118-119`), and the `merge` reviser operation (`prompts.py:150`).

**OS4** - Each candidate carries `doc_id` plus `also_in` for folded copies (`graph.py:111`, `139-142`); `_sources` computes requirement sources from candidate IDs (`graph.py:480-489`, `render.py:18-26`), rendered per requirement as "Derived from:" (`render.py:145`) and as a document→requirement matrix (§7, `render.py:160-166`); `check` flags requirements without sources (`graph.py:296`) and the reviewer checks traceability (`prompts.py:132`).

**OS5** - `DraftRequirement.name` (3-8 words) and `description` ("One paragraph (3-6 sentences)") (`reqnet/schemas.py:64-69`); consolidator prompt mandates the short name + paragraph with concrete details (`prompts.py:91-95`); `check` flags too-short descriptions (< 30 words) and too-long names (`graph.py:297-298`); reviewer has a `quality [OS5]` issue type (`prompts.py:126-127`); rendered as heading + paragraph (`render.py:138-145`).

**OS6** - A four-level `PRIORITY_SCALE` (P1–P4, MoSCoW-like) is defined once (`reqnet/prompts.py:6-20`), injected into the consolidator and reviser prompts (`prompts.py:96-98`, `161-163`), printed in §2 of the document (`render.py:107-110`); each requirement has `priority` + `priority_rationale` based on evidence (`schemas.py:68-69`), with `priority_signals` captured by the extractor (`prompts.py:41-42`, `schemas.py:32`).

**OS7** - Consolidator enforces consistent vocabulary and resolves conflicts by authority (later date > earlier draft; consensus/constraint > single wish) using inferred document dates/types (`prompts.py:95-103`); `check` detects glossary-forbidden synonyms (`graph.py:309-315`); reviewer flags `conflict` and `terminology` issues and builds a glossary (`prompts.py:120-123`); reviser must apply the glossary in rewritten text (`prompts.py:160-161`); glossary rendered in §4 (`render.py:120-129`).

**OS8** - Extractor instructed to extract every need ("when in doubt, extract") (`prompts.py:31-36`); consolidator must place every candidate id exactly once (`prompts.py:86-87`); organizer must assign every candidate (`prompts.py:73-75`); `check` computes uncovered candidates deterministically (`graph.py:293-295`); the router blocks termination while candidates are uncovered (`graph.py:368`); reviser handles gaps via `add`/`attach` (`prompts.py:153-156`); coverage is reported in §8 with any remaining uncovered candidates (`render.py:171`, `180-184`).

**OS9** - Extractor flags suspicious/rejected items rather than dropping them (`prompts.py:46-48`); consolidator and reviser move them to `discarded` with a category, reason and conflicts (`prompts.py:104-106`, `151-152`); the `Discard` model with `DiscardCategory` enum (conflict/superseded/nonsensical/out-of-scope/not-a-requirement/infeasible) (`reqnet/schemas.py:15-22`, `73-79`); reviewer checks the blacklist both ways (`prompts.py:130-131`); rendered as §6 "Discarded Requirements (Blacklist)" table with category, reason and conflicts (`render.py:147-158`, JSON `render.py:195-196`).
