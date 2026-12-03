# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: ReAct is an interesting choice here (it also works as a topology of agentic network); particularly elaborate reasoning on framework choice

## Task 2
- Awarded: 1b
- Commentary: at least some commentary here would be appropriate; I see visualisations are in solution to Task 4

## Task 3
- Awarded: 1b
- Commentary: the answer is really super simple, but I'm assuming this references tokens per unit and cost in Task 4; which are of course nice economy-related metrics

## Task 4
- Awarded: 2b
- Commentary: pity that all the scores were the same, so statistical tests could not detect difference; but it would be possible to perform statistical tests on inference times; I appreciate the detailed discussion of limitation of this experiment; a violin plot of inference times might have been interesting

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: cool that you name your project - that makes it a framework that can be worked on further; pretty intricate network with nice step explanations, explicit design choices and limitations discussion; good that you cap the iterations; there are nice extra fields in generated document - introduction, priority rationale, quality assurance inverse traceability; working with edit operations rather than full texts is nice; map-reduce usage is nice ('Send'); the disk cache, mermaid graph, and mock backends are nice details; use of deterministic Jaccard is nice
- Breakdown:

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
