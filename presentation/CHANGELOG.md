# Significant changes and evidence

## Florian import

Remote main at 147fa6f contained only a placeholder demo/02_rag/results.md. Local `Florians shit` contained `02_rag.zip` and `run_rag.py`. Copied both unchanged to contributions/florian; imported ZIP's 02_rag files into demo/02_rag, excluding macOS metadata. Preserved remote placeholder in demo/02_rag/original_repository/results.md. Original source folder remains intact as a safety copy. Florian's implementation uses form-feed slide chunks, BM25 plus optional nomic-embed-text cosine similarity, top-k 4, local Ollama chat, and distinct supplementary experiments. No replacement framework introduced.

## Answer-key correction

Rendered original L5 p10 states significance concerns real relationships rather than random chance and does not measure importance/effect size. It does not mention sample size. L10 p14 does discuss large samples and tiny differences. Corrected Q10 explanatory wording only; question unchanged. Both rendered pages are in assets/screenshots. Visually checked L5 p8 N=10/.05 is 0.632, and L10 p15 explicitly gives Pearson thresholds 0.2/0.5/0.8; these answers remain unchanged.

## Local-only UI binding

Original Compose published port 3000 on every interface. Changed to 127.0.0.1:3000:8080 to satisfy local-only demo requirements. Version remains v0.13.5, authentication remains enabled, volume preserved.

## Fresh evaluation

New runner reuses Florian's loader and retrieval without overwriting his supplied results. Historical and newly executed results remain separate. Consult results/evaluation_report.md for actual settings, scoring and limitations.

## WebUI embeddings and private presets

The first pinned-container startup attempted a separate Hugging Face model download. Downloaded and smoke-tested Ollama nomic-embed-text (768 dimensions), configured it in Compose, and updated the already-persisted embedding settings through `/api/v1/retrieval/embedding/update`. Environment defaults alone do not overwrite seeded volume settings. Indexed only the two original extracted texts; no answer keys, responses, or supplements in the primary collection. Created private RAG and Quiz presets on qwen2.5:3b. Generated account credentials remain in ignored `.runtime/webui-login.json`; no credential is included in evidence. Actual API retrieval and response returned 0.716 with source marker [1]. A bare API call without a collection attachment correctly refused; that failed trial remains saved separately. The API smoke explicitly sends the collection in `files`, matching the knowledge attachment needed in the UI. No visual browser verification is claimed.

## Coach intervention

The original frozen coach prompt leaked answers and mishandled partial credit in actual tests. A separately named live-v2 prompt improves answer withholding and grounded feedback but remains imperfect. Eight transcripts retain both sets of outcomes. Only the live Quiz preset uses v2; benchmark C remains frozen.

## Native WebUI retrieval-template repair

The initial native schedule question hallucinated grade-weighting claims despite a course-only preset. Inspection of the installed pinned version's persisted retrieval configuration found a conflicting default: when sources lack the answer, its RAG template explicitly instructs the model to answer from its own knowledge. The exact original template and settings are preserved in `results/webui_retrieval_settings.json` (TOP_K 10, chunk size 1024, overlap 100, native hybrid search disabled). This conflict is concrete evidence requiring a small configuration repair; it does not prove that the template alone caused every failure.

Added `demo/03_exam_coach/webui_rag_template.txt`, enforcing course-only evidence, numeric source IDs and distinction between starting a quiz and evaluating an attempt. The setup helper applies it through the installed `/api/v1/retrieval/config/update` endpoint; neither Florian's runner nor frozen benchmark prompts/results were changed. This is a separately labelled post-benchmark native-WebUI intervention.

`results/webui_smoke_20261203T001233Z.json` preserves the first repaired run: the schedule question now refused, and smoking/mortality remained 0.716, but it cited nonexistent source ID [3] when supplied IDs were 1/2. Qwen still repeated the quiz question. Separate native 8B trials are retained under `webui_live8b_quiz*.json`; partial behavioural improvements do not establish full coach compliance. Later template wording is saved as its own configuration intervention; final status records any subsequent retest. Both original failures and repaired-condition limitations remain available.

## Credential filename and actual restart

The generated account was initially saved as JSON in `.env`, which Docker Compose attempted to parse as dotenv syntax during a real startup test. Moved the private JSON to ignored `.runtime/webui-login.json` and updated the helper; no credential was committed or copied into evidence. This repairs a reproduced startup failure rather than bypassing Compose parsing.

`results/restart_smoke.json` verifies an actual container stop/down and startup without deleting its volume. Health returned after 35.201 seconds; authentication, the original-text collection, both core presets and one MCP connection survived. A third experimental 8B preset was created after this restart and is not included in that preservation check. No visual browser verification or recording is implied.

## Final native retests

`results/webui_smoke_20261203T001543Z.json` passed factual/source lookup and missing-schedule refusal after the final template wording; Qwen quiz feedback still repeated its question. The latest native 8B trial, `results/webui_live8b_quiz_20261203T001706Z.json`, asked one R-squared question, waited and correctly graded the attempt, but omitted its citation. The earlier `...001356Z.json` trial cited the wrong slide L5 p13. The separately named **Exam Coach - Live Quiz (8B)** preset is recommended for that honest interactive/citation-limit demonstration; it is not included in benchmark C. `../demo/04_mcp/evidence/webui_mcp_20261203T001527Z.json` confirms a further actual native MCP success after restart, with correct value and URL. No earlier failed or incomplete trace was overwritten.
