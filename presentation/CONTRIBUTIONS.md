# Contributions and change attribution

## Existing repository

The inspected history has six commits through `147fa6f`, all authored under account `r0991366`. They introduce material/project context, demo steps, Docker setup, setup guidance, plain-model responses and a draft deck/slide updates. The baseline README refers to Arwen; preserve attribution without inventing responsibilities for other group members. No separate Florian-authored Git commit was present in that history.

## Florian's supplied work

The user supplied `Florians shit/02_rag.zip` and a standalone `run_rag.py` outside the repository. The archive README explicitly identifies Florian as RAG owner. It contains Python retrieval/evaluation code, usage notes, raw JSON responses and manually scored Markdown for original texts and image supplements. The completion work imports and preserves this material; the repository's placeholder RAG results are retained under `demo/02_rag/original_repository/` rather than silently discarded.

Architecture: standard-library Python, page-level chunks, local Ollama embeddings, BM25/hybrid ranking, top-four retrieval, source-labelled prompts and independent condition runs. Its manual WebUI instructions are distinct from an automated integration. Keep the supplied run's model/settings/date attached to its evidence. Do not attribute new repairs, runtime configuration or fresh evaluations to Florian unless he actually made them.

## Completion work

The completion branch audits environment and sources, imports Florian's work, and creates the presentation handoff. Completed evidence includes 48 controlled Qwen responses with semantic scores and review flags; a separate real-embedding hybrid smoke; original/v2 and separate 8B quiz transcripts; local native WebUI ingestion, presets and source lookup through its APIs; and actual native MCP execution with a saved conversation and source URL. Failures are retained, including the native WebUI schedule hallucination and unreliable quiz feedback. Exact significant fixes and restart tests belong in the lead agent's change log/status. The handoff author created the presentation narrative, operator script, source-image inventory and four SVG/PNG/Mermaid architecture assets. No browser screenshot or recording is implied by backend/API tests.

No remote push, merge or teammate-work deletion is authorized as an automatic completion step. Current Git status is the final authority for modified files; a document mentioning a branch is not proof of a commit.
