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

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: notes on each architecture are very detailed - I'd like to believe it came from more than single prompt; nice that you inquired about differences between architectures

## Task 2
- Awarded: 1b
- Commentary: the ADR has the most parts it should have; the decision is nicely explicit, but the reason why it was chosen is missing, "so modules could later be extracted" is not reasoning, it's more like high-level implementation plan

## Task 3
- Awarded: 2b
- Commentary: pity that you did not see much difference with the skill - perhaps you had a strong model, a skill is what is supposed to help you much easier (less interaction, less detailed prompts) revisits of a path that was difficult to walk when you walked it the first time; the skill is very detailed, nice that you require conversation record - we originally wanted it as basis for creating the skill and lecturer's assessment, but can be useful for auditing even on re-runs; quality checks section is good to have; the last 'Style' section is a very nice touch; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 6b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 1b
- Commentary: AST-based (code-unit-aware) chunking with size-based fallback is exactly the kind of thing we'd want to see here; personally I think headers of a code unit do not necessarilly

## Task 3
- Awarded: 2b
- Commentary: great that you use an embedding model; cool that you delve into the task and make a comparison of embeddings methods (TF-IDF is frequently used, LSA mention is nice because it is less frequent - In ancient times, I had built my own LSA vectors from a large corpus, the computations took weeks on CPU) and retrieval configurations; nice touch with the role option and explicit ranking formula; npz is okay for storage, vector database would have been more interesting

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 1b
- Commentary: great that all the test cases worked with your setup

## Bonus 1
- Awarded: 1b
- Commentary: super cool that you base your proposal on empirical findings reported in papers (a random check I did hints that neither the papers nor their contents are hallucinated); structural lookup as primary context retrieval is a very reasonable choice; RAG may provide extra information that cannot be deterministically discovered, such as reposiotory-level consistency; cool that you analysed the influence of chunk count; your idea of a method appearing in different forms is nice; great remark about need to sandbox the codes

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task4 - I also found https://github.com/anthropics/claude-code/issues/27359 but perhaps overkill for this lab - a custom agent is a good option; task 10 - you don’t mention chat interfaces (outside your harness) - you don't use them at all? Do you commonly try spawning subagents (weak model as subagent for big task, strong(expensive) model for orchestration)?

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b

# Week 09 Large Repository
- Awarded: 5b out of 5b
- Commentary: cool that you invoke agent via code to ensure more trustworthy comparison; nice that you also include explanation of your scores; nice that grep+agents worked well for you; you are right about the cost to obtain the agents.md files - it makes sense particularly if you intend to perform a lot of tasks/ask a lot of questions about the repository - after certain threshold, the savings can be huge; hope the token consumption did not cause you too much trouble on that day; pity that the rude disappointed - maybe it would help if the task was difficult enough for Sonnet/Opus to provide weak answer in 'basic' (or any other mode) first; the rude mostly helps when your agent jams and refuses to respect some rules or constraints (recently, mine refused to stop trying to access external directories despite repeated instructions not to until I wrote 'F*ck!!!'); the experiment's size/relevance is limited, the assignment was trying to be mindful of your tokens, hopefully you will keep these approaches in mind in future

## Task 1 - Basic
- Awarded: 1b

## Task 2 - Rude
- Awarded: 1b

## Task 3 - Hierarchic Agents.md
- Awarded: 1b

## Task 4 - Hierarchic Agents.md + Grep
- Awarded: 1b

## Task 5 - Comparison
- Awarded: 1b