# Project status — initial audit, 3 December 2026

This is the initial audit; presentation/PROJECT_STATUS.md records the final verification state.

| Component | Existing implementation | Verification status | Problems | Remaining work | Priority |
|---|---|---|---|---|---|
| Repository | Six commits, main only; fresh clone 147fa6f | Complete and verified | No Florian commits in remote | Preserve imported attribution | P0 |
| Florian RAG | Local ZIP and standalone runner; imported into demo/02_rag | Implemented but unverified | Remote only had placeholder; direct Ollama rather than WebUI integration | Reproduce and inspect answers | P0 |
| Raw material | Two original PDFs, 22 and 31 pages | Complete and verified | Image text absent from extraction | Preserve PDFs and inspect relevant pages | P0 |
| Answer key | Twelve questions | Partially implemented | Q10 incorrectly assigns sample-size claim to L5 p10 | Correct against rendered PDF | P0 |
| Baseline | Historical Markdown responses | Implemented but unverified | Unexpected calendar/code output, missing controlled metadata | Fresh controlled run | P0 |
| Ollama | Native 0.40.19, local qwen2.5:3b | Partially implemented | Chat not yet smoke-tested, embedding absent | Run generation and embeddings | P0 |
| Hardware | Windows 11 Pro, 32 GiB RAM, RTX 4070 Ti SUPER 16 GiB | Complete and verified | Model load latency unknown | Measure real timings | P0 |
| Open WebUI | Compose pinned v0.13.5 | Partially implemented | Docker daemon initially stopped | Start Docker, image, account, verify model and ingestion | P0 |
| Coach | Draft system prompt | Partially implemented | No preset or verified interaction | Freeze prompt and run quizzes | P1 |
| MCP | No implementation found | Missing | No tool server or invocation evidence | Minimal read-only MCP integration | P1 |
| Evaluation | Historical baseline + supplied Florian JSON/Markdown | Partially implemented | Unequal provenance and weak automatic scoring | Raw fresh calls, scored CSV/JSON/report/chart | P0 |
| Presentation | Existing PPTX and outline | Partially implemented | No technical handoff or verified screenshot index | Script, diagrams, evidence, limitations | P0 |

Minimum delivery path: preserve Florian's retrieval, run one complete fresh comparison, bring up the pinned UI, verify document ingestion and coaching, document MCP separately, and hand over actual evidence. Never index test_questions.md or results.
