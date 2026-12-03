# Final verification status — 3 December 2026

The stack and evidence package are usable for a practical presentation. The strict definition of done is **not fully met**: coaching compliance remains unreliable, human score confirmation and visual UI checks are outstanding, and there are no screen recordings. Demonstrate observed limits honestly.

| Component | Existing implementation | Verification status | Problems | Remaining work | Priority |
|---|---|---|---|---|---|
| Repository audit | Fresh clone147fa6f, six commits, main only | Complete and verified | No Florian commits in remote | None; do not infer missing authors | P0 |
| Florian import | ZIP runner/results/README imported; standalone alternate preserved | Complete and verified | Remote had only placeholder | None; byte-identical archive runner asserted | P0 |
| Florian retrieval | Slide chunks53, supplements62; hybrid BM25/cosine | Complete and verified | Cross-slide retrieval misses, citation-only generations | Explain failures; no replacement required | P0 |
| Original PDFs | L5 22 pages, L10 31; raw hashes saved | Complete and verified | Images missing from text extraction | Originals unchanged; relevant source images saved | P0 |
| Answer key | 12 original questions; Q10 explanation corrected | Complete and verified | Q11 abstention score ambiguous | Human scoring confirmation | P0 |
| Ollama chat | Native0.40.19, qwen2.5:3b; optional dolphin-llama3:8b | Complete and verified | Cold start latency; instruction failures | Warm up before presenting | P0 |
| Embeddings | nomic-embed-text,768 dimensions | Complete and verified | Model originally absent | Downloaded; actual embeddings tested | P0 |
| Hardware | Windows11Pro,32GiB,RTX4070TiSUPER16GiB | Complete and verified | Timing affected by cold start/queueing | Keep power connected | P0 |
| Open WebUI | Pinnedv0.13.5, localhost3000, auth retained | Complete and verified by API | Browser access host unavailable | Manual visual check | P0 |
| Native document ingestion | Private collection, only two extracted texts | Complete and verified by API | Native chunks differ from Florian benchmark | Keep comparison separate | P0 |
| Native source answers | Smoking answer0.716 with source payload | Partially implemented | Other runs mis-cite or hallucinate unsupported policies | Use saved successful evidence and show limitations | P0 |
| Plain baseline | 12 fresh independent calls | Complete and verified | Four outputs hit token cap | Disclose; no selective replacement | P0 |
| Controlled RAG evaluation | B/C/S12 calls each, CSV/JSON/raw/retrieved passages | Complete and verified execution | Semantic scores assigned by agent | Human confirm ambiguous scores | P0 |
| Exam Coach | FrozenC, separatev2, native 8B trials through001706 | Partially implemented | Partial-credit and citation failures; latest8B feedback omitted citation | Confirm saved preset prompt in UI; show actual transcripts | P1 |
| Sample questions | Generated practice examples | Complete and verified provenance | No authentic historical exams supplied | Label generated, never historical | P1 |
| MCP standalone | Official SDK1.28.0, stdio and StreamableHTTP | Complete and verified | Original model answer omitted URL | Recorded honestly | P1 |
| Native WebUI MCP | Configured fixed NIST tool, saved completed native trace | Complete and verified by API | Initial two API attempts incomplete; later completed | Browser visual inspection outstanding | P1 |
| Read-only tool boundary | One fixed HTTPS page, no arguments/shell/filesystem | Complete and verified | Live network required | Saved page explicitly manual fallback | P1 |
| Startup/restart | PowerShell script, stopped/recreated container | Complete and verified | Initial credential filename conflicted with Compose; fixed | Private login now.runtime/webui-login.json | P0 |
| Presentation handoff | Full45-minute script, outline, notes, sources, diagrams | Complete and verified files exist | Slide deck intentionally not built | Give HANDOFF and assets to Claude | P0 |
| Charts/diagrams/source renders | AccuracySVG/PNG,4 architectureSVG/PNG,11 sourcePNG | Complete and verified | Illustrations are not execution screenshots | Use correct captions | P1 |
| Application screenshots | None | Blocked | Browser host unavailable | Capture manually after signing in | P1 |
| Backup recordings | None; actual transcripts/JSON available | Missing | Recording UI unavailable | Recording instructions in DEMO_SCRIPT | P2 |
| Repeated full benchmark | Single run per question | Missing | Prioritized complete first comparison | Optional, not required for indicative findings | P2 |
| Timed rehearsal | Presenter script only | Missing | Requires human operator/audience timing | Perform one rehearsal before session | P1 |

## Numerical evidence

48 fresh qwen responses: strict correct A2/12, B4/12, C7/12, S5/12. Hallucinations3/12,0/12,1/12,0/12. Q11 strict scoring is ambiguous; accepting safe refusals changes B to5/12 and C to8/12. Scores are agent semantic review, human confirmation pending. Six additional hybrid calls and twelve direct coaching interactions are separate, not added to the main denominator. Native WebUI trials and MCP tasks are separate again.

## Key evidence files

- `results/results.csv`, `results/results.json`, `results/evaluation_report.md`, `results/raw_responses/`.
- `results/hybrid_smoke.json`; `../demo/03_exam_coach/TRANSCRIPTS.md` and `DOLPHIN_TRANSCRIPTS.md`.
- `results/webui_setup.json`, `webui_rag_chat_with_knowledge.json`, `webui_smoke*.json`, `webui_rag_schedule_failure.txt`.
- `results/webui_retrieval_settings.json` preserves the original conflicting fallback template. `../demo/03_exam_coach/webui_rag_template.txt` is the separately tested repair.
- `../demo/04_mcp/evidence/webui_mcp_20261203T000510Z.json`: completed native call, correct-0.90, NIST URL. Saved chat: http://localhost:3000/c/d0331361-bd77-4fd6-a821-9441ef21e815.
- `results/restart_smoke.json`: health after actual stop/start35.201seconds, account/collection/presets/MCP configuration retained.
- `results/webui_live8b_quiz_20261203T001706Z.json`: latest native8B quiz waited and graded correctly, but omitted a citation. Earlier `...001356Z.json` cited the wrong slide.

## Git and privacy

Work is on `completion/presentation-ready`; nothing committed, merged or pushed. Credentials, environments, caches and runtime logs are ignored. Original local Florian folder remains intact as a safety copy; imported copies are in the main project. No raw PDF, existing slide deck or teammate baseline was deleted or overwritten. The old remote RAG placeholder was archived before import.

## Remaining verification

Read-only API inspection after Docker Desktop was opened confirmed the WebUI container is healthy; the original-text collection contains exactly `L5_Correlation.txt` and `L10_Statistical_Significance.txt`; and all three presets attach that collection. `Exam Coach - Quiz` uses `system_prompt_live_v2.txt`; `Exam Coach - Live Quiz (8B)` uses the latest `system_prompt_webui.txt`. The setup helper only assigns that latest prompt when creating a missing Quiz preset, and does not update an existing preset. The RAG preset uses its own short grounding prompt. Browser UI verification, human review of ambiguous Q11 scoring, actual application screenshots, recordings and timed rehearsal remain outstanding.
