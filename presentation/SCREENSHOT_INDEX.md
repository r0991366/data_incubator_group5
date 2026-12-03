# Evidence image and recording index

Do not treat this list of desired captures as proof they exist. The lead agent rendered 11 original PDF pages into `assets/screenshots/`; these are genuine **source page renders**, not Open WebUI screenshots. Use filenames in that directory for source-slide comparisons. Check the final inventory for later UI captures.

## Available source images

All images below are rendered from the unmodified repository PDFs on 3 December 2026. They contain course source material, not model responses. No model/run ID applies.

| File in `assets/screenshots/` | What it demonstrates | Suggested use |
|---|---|---|
| `L5_Correlation-p4.png` | Smoking/mortality Pearson r=0.716 | RAG source lookup Q1 |
| `L5_Correlation-p6.png` | r=0.94 explains 88.4% of variance | Q2 arithmetic and supplied historical error |
| `L5_Correlation-p8.png` | Dutch critical-values image table; N10/.05 is 0.632 | Extraction failure and supplement intervention |
| `L5_Correlation-p10.png` | Significance tests a real relationship, not importance; no sample-size claim here | Corrected Q10 duplicate-title key |
| `L5_Correlation-p13.png` | Police/crime example; correlation does not imply causation | Q12 and coach feedback source |
| `L10_Statistical_Significance-p2.png` | Study-time/exam-grade r=-0.798 | Q5 answer split across adjacent pages |
| `L10_Statistical_Significance-p3.png` | Simpson's paradox explanation | Q5 adjacent-page retrieval limitation |
| `L10_Statistical_Significance-p6.png` | Drug A/B cure counts pose a question without a verdict | Q11 misleading-premise handling |
| `L10_Statistical_Significance-p14.png` | Large samples make tiny differences significant | Q10 duplicate-title comparison |
| `L10_Statistical_Significance-p15.png` | Course-specific Pearson thresholds 0.2/0.5/0.8 | Q3 baseline/RAG comparison |
| `L10_Statistical_Significance-p24.png` | Permutation standard deviations 166.1 and 20,932.9 | Q6 factual scoring |

## Available non-image execution evidence

`../demo/04_mcp/evidence/run_20261202T235343Z.json` is a genuine successful SDK/stdio MCP trace, not a screenshot. It identifies the local model, native tool decision, protocol operations, tool output and final answer. `streamable_http_smoke.json` verifies the separate HTTP transport. Native WebUI execution is independently verified by `webui_mcp_20261203T000510Z.json`: completed MCP function call, live page data and correct -0.90 answer with NIST URL. These are backend/API evidence; no visual UI screenshot is implied.

`results/webui_setup.json`, `webui_rag_chat_with_knowledge.json` and `webui_smoke.json` contain actual native WebUI ingestion, retrieval, model and behavioural observations. The source lookup succeeded; the schedule/grade-weight refusal check failed with unsupported claims. The originals and live-v2 coaching transcripts are in `../demo/03_exam_coach/TRANSCRIPTS.md` and separate JSON files. These are genuine textual/API artifacts, not screenshots.

Later repair evidence remains separate: `results/webui_retrieval_settings.json` preserves the conflicting original fallback template; `webui_smoke_20261203T001233Z.json` shows repaired refusal with an invalid factual citation; `webui_smoke_20261203T001543Z.json` passes the final factual/source and refusal checks while quiz grading remains unreliable. Latest `webui_live8b_quiz_20261203T001706Z.json` contains the successful two-turn larger-model quiz with omitted citation; earlier `...001356Z.json` contains the wrong-slide citation. `restart_smoke.json` verifies preserved data and health after 35.201 seconds. Native MCP evidence `../demo/04_mcp/evidence/webui_mcp_20261203T001527Z.json` succeeds after that restart, including source URL. None is a visual screenshot.

`assets/diagrams/plain`, `rag`, `mcp` and `exam-coach` each have `.svg` and `.png` explanatory versions. These are architecture illustrations; never caption them as execution screenshots.

| Evidence required | Status at documentation drafting | Suggested slide / use |
|---|---|---|
| Original L5 critical-values table, p.8 | Source render reported available | Extraction limitation |
| Original L10 effect-size slide, p.15 | Source render reported available | Q3 answer-key verification |
| Both duplicate-title source slides | Source renders reported available | Ambiguity explanation |
| Open WebUI landing/model selection | API healthy and presets visible; visual capture missing | Stack introduction |
| Plain model response, configuration visible | Missing / not verified by author | A demo backup |
| Original-text knowledge file list | Both files API-verified; UI capture missing | B experimental controls |
| RAG response with opened supporting citation | Answer/source API-verified; opened citation UI capture missing | B evidence |
| Actual failed RAG answer and retrieved passage | Fresh benchmark and native WebUI failure text exists; UI capture missing | Limits |
| Supplemented result and source | Fresh Q4 numeric correction saved; UI capture missing | Separate intervention |
| Coach question, student attempt, feedback | Actual original/v2 transcripts saved; compliance partial, UI capture missing | C demo backup |
| MCP settings without secrets | Native connection API-verified; UI capture missing | Tool setup |
| Actual MCP arguments, returned page data and answer | SDK and native WebUI JSON traces available; UI screenshot missing | D demo evidence |
| Demo recordings | Missing / not verified by author | Playback fallback |

Capture using a real browser/app screenshot, with enough surrounding UI to identify model, condition and citation. Remove names, emails, tokens and unrelated private chats. Add each new artifact with filename, date, model/run ID, condition, exact demonstration and suggested slide. Do not create mock interfaces or synthetic model responses. Architecture SVGs are explanatory diagrams, not screenshots.
