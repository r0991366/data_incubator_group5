# Presentation handoff — UCLL Data Incubator, Group 5

This document is the entry point for Claude or another slide author. Build a 45-minute presentation for Thursday 3 December 2026, lecturer Wim Bertels. The project is a local AI Exam Coach and a practical continuation of earlier presentations about hallucinations. Do not generate benchmark values, screenshots, tool traces or successful demo claims that are absent from this repository.

## Read these files together

- `../PROJECT_PLAN+CONTEXT.md`: project source of truth and settled scope.
- `PROJECT_STATUS.md` or `../PROJECT_STATUS.md`: latest component verification and blockers.
- `RESULTS_SUMMARY.md` and `results/`: use fresh execution evidence here when available.
- `DEMO_SCRIPT.md`, `PRESENTER_NOTES.md`, `SLIDE_OUTLINE.md`: operator actions, narration and timing.
- `ARCHITECTURE.md`, `assets/diagrams/`: distinguish the implemented Python pipeline from the intended WebUI integration.
- `SCREENSHOT_INDEX.md`: actual evidence inventory and missing captures.
- `SOURCES.md`, `CONTRIBUTIONS.md`, `TROUBLESHOOTING.md`: attribution, references and recovery.

## Background and objectives

The system uses an existing local foundation model; we do not train a model. Ollama runs the model on the laptop. Open WebUI is the operational user interface, verified through its backend APIs. RAG retrieves course passages before answering. An Exam Coach prompt guides interactive quizzes, with incomplete behavioural compliance. MCP connects a read-only educational tool whose page is absent from the document collection. Knotwork, cloud LLM APIs and a new custom frontend are out of scope.

The practical questions are whether grounding improves course-specific answers, whether the model admits missing evidence, which failure mechanisms remain, and whether an external tool can supply genuinely new information. A system prompt guides behaviour; it does not enforce correctness. A citation can exist and still fail to support an answer. MCP access does not establish that the model used a tool correctly.

## Existing work and preservation

Git history contains six initial commits through `147fa6f`, attributed to repository account `r0991366`; contributor details are in `CONTRIBUTIONS.md`. Existing work includes educational PDFs, extracted texts, manually generated image transcriptions, the 12-question benchmark, Docker Compose, setup notes, baseline responses and a draft PowerPoint. Florian's separate `02_rag.zip` and `run_rag.py` were provided outside the repository. The archive is attributed to Florian by its README and the user's instruction; it is not represented by a Florian Git commit in the inspected history.

Florian's implemented evaluation is a standard-library Python program calling Ollama directly. It splits extracted text on PDF page separators; a slide is a chunk. Retrieval combines equally weighted normalized BM25 and embedding cosine similarity, defaults to top four chunks, uses `nomic-embed-text`, and falls back explicitly to BM25 if embedding is unavailable. It supplies source labels and a grounding prompt. It runs extracted-only and extracted-plus-supplement conditions separately. This is a working architectural contribution to preserve. Its README gives a manual Open WebUI setup procedure; that is distinct from verified automatic WebUI integration.

## Stack and initial environment evidence

The repository pins Open WebUI Docker image `ghcr.io/open-webui/open-webui:v0.13.5`. Ollama runs natively and the container connects to `host.docker.internal:11434`; browser URL is `http://localhost:3000`. Florian's supplied run uses `llama3.2:3b`, temperature 0.1, context 4096 and `nomic-embed-text` embeddings. The completed laptop setup explicitly uses native Ollama `nomic-embed-text` for WebUI embeddings too, with 768-dimensional vectors. This replaces the repository's initially documented WebUI default model and avoids an unprepared Hugging Face model download.

Initial inspection found Windows, Python 3.14, Git, Ollama, Docker CLI, and an NVIDIA RTX 4070 Ti SUPER with 16,376 MiB VRAM. Ollama listed `qwen2.5:3b` and several other local models; the historical `llama3.2:3b` and embedding model were initially absent. Docker CLI initially could not reach its daemon. Hardware presence, model listing and Compose code are not end-to-end verification. The latest status report and fresh result metadata supersede this initial snapshot. Use exact model identities from the actual run; never label a Qwen run as Llama or compare a new run to historical data as if model and environment were controlled.

Subsequent checks found Windows 11 Pro, 32 GiB physical RAM and Ollama 0.40.19. The fresh benchmark selects the installed `qwen2.5:3b`, temperature 0.1, context 4096, seed 42 and maximum 384 generated tokens. The main RAG comparison explicitly uses Florian's BM25 mode; this is not his hybrid historical condition. `nomic-embed-text` was downloaded later for local embedding verification and separately labelled hybrid checks. The pinned Compose binding was restricted to `127.0.0.1:3000:8080`; authentication and the persistent application volume are retained.

## Operational Open WebUI setup — API verified, visual UI unchecked

The local pinned WebUI is healthy. An authenticated local presenter account was created; its private credentials are in ignored `.runtime/webui-login.json`, never in this handoff. The collection **Exam Coach - Original L5 + L10** contains only `L5_Correlation.txt` and `L10_Statistical_Significance.txt`, both processed successfully. Neither answer key nor result files were uploaded. Source retrieval and embeddings were checked through the installed APIs.

Two saved presets use local `qwen2.5:3b`: **Exam Coach - RAG** (`exam-coach-rag`) and **Exam Coach - Quiz** (`exam-coach-quiz`). The Quiz preset uses the separately labelled live-v2 prompt, not the frozen benchmark-C prompt. Their attached collection is also supplied explicitly in the tested API requests. A bare API call relying only on preset metadata refused; the call with explicit collection attachment correctly answered smoking/mortality r=0.716 with source marker and returned source text. For live use, explicitly attach the original-text collection and inspect the source instead of assuming a preset name proves grounding.

A third preset, **Exam Coach - Live Quiz (8B)** (`exam-coach-live`), uses the already-installed `dolphin-llama3:8b`. It is the recommended separately labelled live quiz example because its latest tested two-turn interaction asked one question, waited, and correctly graded the attempt. It omitted a citation in `results/webui_live8b_quiz_20261203T001706Z.json`; an earlier successful trial cited the wrong PDF page (`...001356Z.json`). This is an interactive success **and** citation limitation, not full coach compliance or benchmark C.

Evidence: `results/webui_setup.json`, `webui_rag_chat.json` (bare-call refusal), `webui_rag_chat_with_knowledge.json` (successful explicit attachment), and `webui_smoke.json` (full smoke outcomes). An actual out-of-scope WebUI question about exam timing/grade weights produced invented weighting claims from unrelated study-time material despite a citation marker. This is a genuine additional RAG failure, separate from the controlled benchmark. Backend quiz responses also need behavioural review. Browser automation could not reach the user's host application, so no visual UI verification or UI screenshots are claimed.

Inspection then found that the pinned version's default retrieval template explicitly allowed answering from model knowledge when retrieved sources lacked the answer. That conflicts with the course-only preset. The exact original template and native settings (top-k 10, chunk size 1024, overlap 100, hybrid search disabled) are preserved in `results/webui_retrieval_settings.json`. The smallest repair replaces that template through the supported retrieval configuration endpoint using `demo/03_exam_coach/webui_rag_template.txt`, while preserving the original and leaving the controlled benchmark unchanged.

In the separately labelled repaired native condition, `results/webui_smoke_20261203T001233Z.json` shows the schedule question appropriately refused. The factual 0.716 answer remained correct, but it cited ID [3] when only source IDs 1/2 were available: a genuine citation failure. Qwen quiz feedback still repeated a question. Additional native 8B trial transcripts are preserved in `webui_live8b_quiz*.json`. The latest `webui_live8b_quiz_20261203T001706Z.json` successfully asked one R-squared question, waited for the attempt and correctly graded it, but omitted the citation. The earlier `...001356Z.json` run cited L5 p13 instead of the relevant p5/6. This intervention is not a rerun of A/B/C/S and has no new aggregate accuracy score.

The final repaired native smoke, `results/webui_smoke_20261203T001543Z.json`, passed both factual/source and missing-schedule checks: 0.716 with a valid supporting numeric citation, and an appropriate refusal. Qwen quiz feedback still repeated a question. Earlier conflicting/default-template and invalid-citation responses remain preserved. A successful limited smoke does not erase those genuine failures or establish an overall native-WebUI benchmark score.

## Knowledge base and benchmark

The two unmodified PDFs are `data/raw/L5_Correlation.pdf` (22 pages) and `L10_Statistical_Significance.pdf` (31). L5 covers correlation, ranks, causation, autocorrelation, Granger causality and logarithms. L10 covers significance, tests, multiple comparisons, effect size, permutations, sampling and Monte Carlo simulations. Extracted texts are primary RAG input; `data/supplements/L5_L10_images_as_text.txt` is a separate hand-transcribed intervention for lost image content. Its header says it was transcribed by Claude and must be checked against the PDF.

`test_questions.md` contains six document-answerable questions, three absent-information questions, two ambiguity/premise questions and one control. It is an evaluation artifact and must never be indexed. Question 4 uses the Dutch critical-values image table. Question 10 has a duplicate title across two decks. Question 3 deliberately asks for the course's own thresholds; avoid substituting generic conventions. PDF verification and documented answer-key corrections take precedence over this description.

The original PDF check confirmed Q3's Pearson thresholds 0.2/0.5/0.8 and Q4's N10/.05 value 0.632. It corrected Q10's explanatory key: L5 p10 concerns real versus random relationships and significance versus importance, whereas the sample-size statement belongs to L10 p14. The question wording is unchanged. See `CHANGELOG.md` and the rendered source pages.

## Experimental conditions and interpretation

Keep A plain LLM, B original-text RAG, C RAG with Exam Coach instructions, D MCP external tasks, and optional B+ supplements distinct. Use the same model and comparable settings for A/B/C, fresh independent conversations and unchanged wording. Preserve every raw answer, timing, retrieved passage and failed request. Expected answers belong only in the scorer. A manual rubric must separate correct, partially correct, incorrect, unsupported assertion, hallucination, appropriate uncertainty, citation error and technical failure. A keyword match is provisional, not a final verdict.

For answer accuracy divide correct answers by the explicitly stated number of evaluated questions, including expected refusals. Report uncertainty on absent-information questions with denominator 3 per complete run. Report citation correctness only where citation checking applies and disclose the denominator. MCP success has its own task denominator. This small, nonrandom 12-question set yields indicative results, not statistically conclusive estimates.

## Supplied historical evidence — do not confuse with new verification

Florian's supplied README reports 7/12 fully correct for original-text RAG and 9/12 with supplements, using `llama3.2:3b`. Those are teammate-supplied manual verdicts, not an independently reproduced result. The supplied plain baseline is reported as 1/12, but its raw file contains unexpected tool-like outputs and must be treated cautiously. Do not put these three values in a controlled comparison chart until model settings, tooling and source-based scoring have been reviewed. Fresh results and their report should be the main evidence when present.

The supplied RAG response for Q2 says 6% after misreading `1-r²` as `1-r`, despite retrieving L5 p.6. This is an actual response preserved in the archive, not a manufactured failure; label it as a supplied recorded result until rerun. Q4's missing table demonstrates information loss; an honest refusal is a missed answer rather than a hallucination. Q5 can lose the explanation spread across adjacent slides. Q10 can omit one of two same-title slides. Show whichever cases are supported by the final raw results; do not promise a stochastic failure live.

## Fresh numerical findings — agent scoring, human confirmation pending

The saved fresh run contains 48 genuine responses: one response for each of 12 questions under four conditions. These are terminal/API experiments reusing Florian's retrieval, not measured Open WebUI outputs. All use `qwen2.5:3b`, temperature 0.1, seed 42, context 4096 and output cap 384 tokens. B/C/S use top-four BM25 slide retrieval. C changes the grounding/coach prompt; therefore its difference from B is a prompt comparison, not a different retriever.

| Condition | Strict correct | Hallucinations | Correct abstention on absent topics | Median seconds | Full retrieval |
|---|---:|---:|---:|---:|---:|
| A Plain LLM | 2/12 | 3/12 | 1/3 | 4.133 | Not applicable |
| B Florian BM25 + original prompt | 4/12 | 0/12 | 3/3 | 2.242 | 7/9 |
| C Same BM25 + coach prompt | 7/12 | 1/12 | 3/3 | 2.430 | 7/9 |
| S B + image supplements | 5/12 | 0/12 | 3/3 | 2.199 | 8/9 |

These are source-based semantic scores assigned by an AI agent, with human confirmation pending. Q11 is an explicitly ambiguous strict-scoring decision: accepting safe refusals would change B to 5/12 and C to 8/12. Do not remove that caveat when creating a slide. Hallucination and unsupported-claim flags overlap and are not additive error categories. Four baseline responses reached the output cap. Cold start/queueing affects timings, so the latency columns are observations rather than a hardware benchmark. The small test set and single run cannot establish statistical generality.

Presentation-ready chart: `assets/charts/accuracy.svg`. Detailed rubric, per-question decisions and limitations: `results/evaluation_report.md`. Machine-readable evidence: `results/results.csv`, `results/results.json`, and `results/raw_responses/`.

The strongest genuine fresh examples are A versus C on Q3 (generic versus course-specific thresholds), B versus S on Q4 (image-only table restored by supplementary text), and C Q10 (both title-matching slides retrieved but wrong source attribution). B often gives citation-only output rather than substantive answers, despite finding relevant passages; do not disguise this as successful RAG. C Q12 refuses despite receiving the correct passage. These are real limitations that connect to earlier hallucination presentations.

Eight actual interactive coach tests are preserved in `demo/03_exam_coach/TRANSCRIPTS.md` and the four original plus four v2 JSON transcripts. The original prompt failed several behavioural requirements: examples include leaking an answer, wrong citations and multiple questions. The separately named `system_prompt_live_v2.txt` withheld answers, correctly corrected an incorrect causal claim with a citation and refused the outside query in its tests. It still graded partial answers unreliably and sometimes invited another question before the student's attempt. Coach mode is therefore partially verified, not fully compliant. The operational Quiz preset uses v2; do not attach the original C benchmark scores to that changed prompt.

A separate post-benchmark intervention tried the already-installed `dolphin-llama3:8b`, recorded in `demo/03_exam_coach/DOLPHIN_TRANSCRIPTS.md`. It acknowledged correct answers, corrected a false causation statement and refused missing exam information, but omitted feedback citations and incorrectly accepted a partial answer. Native 8B trials and an experimental third preset were also created, with outcomes preserved separately in `results/webui_live8b_quiz*.json`. These do not establish full compliance and do not change the main Qwen scoreboard or core-preset attribution.

For the strongest actual live-coach sequence, select **Exam Coach - Live Quiz (8B)** with the original-text collection and ask: “Quiz mode: ask one generated question about coefficient of determination. Wait for my attempt.” Then answer: “My answer: The coefficient of determination is r squared. If r is 0.94, then r squared is 0.8836, so about 88.4 percent of the variance is explained.” The latest saved run correctly evaluated this answer but omitted its citation. An earlier run cited `[L5 p.13]` incorrectly; open p13 (causation) beside p5/6 (R-squared) to inspect that failure. The exact repeatable API trial is `python scripts/test_webui_live_coach.py`.

| Configuration | Observed strength | Observed weakness |
|---|---|---|
| Plain local model | Arithmetic and appropriate schedule uncertainty | Generic thresholds and false attribution to unseen slides |
| Original-prompt RAG | All three absent topics safely refused | Frequent citation-only outputs; image information missing |
| Coach-prompt RAG | More substantive grounded responses | Wrong citation, over-refusal and unsolicited questions |
| Supplemented RAG | Q4 numeric table answer becomes available | Does not repair original prompt's general output behaviour |
| MCP external retrieval | Actual local-model tool selection and live NIST retrieval, including native WebUI execution | One task only; SDK run omitted URL, later WebUI run included it |

## Actual MCP implementation and evidence

`demo/04_mcp/` implements a minimal read-only server using official `mcp==1.28.0`. Its sole tool, `fetch_nist_autocorrelation`, accepts no URL arguments and fetches one fixed NIST educational HTTPS page. It grants no shell, arbitrary URL or filesystem access. The page's LEW.DAT lag-5 autocorrelation value is outside the two lecture decks. UCLL was considered first, but verified HTTPS access failed locally; TLS verification was not disabled.

In `demo/04_mcp/evidence/run_20261202T235343Z.json`, the official SDK client initialized the actual MCP session, discovered tools, exposed their schema to local `qwen2.5:3b`, observed its native tool request, called the MCP tool, and returned live page text to the model. The answer correctly gave -0.90. The model omitted the requested URL citation, a real instruction-following limitation. This is one successful external-information task, separate from the 12-question benchmark, and does not establish a general success rate.

`streamable_http_smoke.json` separately verifies HTTP transport operations. Native Open WebUI MCP execution was then verified independently: `demo/04_mcp/evidence/webui_mcp_20261203T000510Z.json` contains the saved-chat tool call marked `tool_type: mcp`, its live result and a correct final answer **with the NIST URL citation**. Open the saved chat at `http://localhost:3000/c/d0331361-bd77-4fd6-a821-9441ef21e815` after local login. The saved native **Exam Coach NIST reader** connection uses `http://host.docker.internal:8765/mcp`. Two earlier native API attempts stopped after a tool decision; they remain labelled incomplete. This is genuine backend execution, not visual browser verification. The saved HTML/text is a manual fallback, not MCP proof. Show the successful recorded trace if a new live invocation fails.

A further native MCP run **after the verified restart** also passed: `demo/04_mcp/evidence/webui_mcp_20261203T001527Z.json`, saved chat `http://localhost:3000/c/6263f740-9aaa-4cf8-a205-657ce6aaee35`. It contains a completed MCP call and correct -0.90 answer with NIST URL. Prefer this latest saved conversation for playback.

## Presentation construction instructions

Follow the 45-minute timing in `SLIDE_OUTLINE.md`: 4 minutes introduction, 16 demos, 7 MCP comparison, 8 evaluation/limits, 5 conclusion and 5 questions/buffer. Prefer 10–12 readable slides and application windows. Include one architecture view, one explicitly labelled results chart, and source-backed failure examples. Add small captions with model, run and source for each response screenshot. Use the supplied draft deck only as background, not proof of implementation.

Use the four SVG/PNG architecture diagrams and editable Mermaid sources in `assets/diagrams/`. They explicitly distinguish API verification from missing visual UI checks. Screenshots and recordings are missing: consult the index rather than creating mock screenshots. Do not describe a Python fetch or saved HTML as successful MCP. A recorded successful MCP trace is available if a fresh live call fails.

## Operator readiness and blockers

Use repository-root PowerShell. Confirm Ollama with `Invoke-RestMethod http://localhost:11434/api/tags`, run `.\scripts\start-demo.ps1`, and open `http://localhost:3000`. Start the MCP endpoint with `.\.venv-mcp\Scripts\python.exe demo/04_mcp/server.py --transport streamable-http` in a separate terminal if needed. Local account credentials are privately stored in ignored `.runtime/webui-login.json`; do not copy them into slides or screenshots. The setup helper applies the repaired course-only native retrieval template; the larger-model live quiz remains explicitly separate from the benchmark. See `../SETUP.md` for exact preparation and smoke commands. Never run `docker compose down -v`: it destroys local application data. Follow `DEMO_SCRIPT.md` for clean-chat controls and `TROUBLESHOOTING.md` for diagnosis. A terminal RAG run is a truthful fallback but is distinct from a WebUI demonstration.

An actual container stop/down and restart passed: `results/restart_smoke.json` records health after 35.201 seconds, retained authentication, original-text collection, both core presets and one MCP connection, with no volume deletion. The experimental third preset was created later and is not part of that preservation assertion.

At this handoff revision, the 48-response benchmark, local embedding checks, original/v2 quiz transcripts, WebUI knowledge/presets and source lookup, repaired native retrieval template, successful final factual/refusal smoke, actual native MCP execution after restart and restart evidence are saved. Important limitations remain: agent-assigned scores await human confirmation; earlier genuine default-template and citation failures are preserved; live quiz compliance is partial and the latest 8B interaction omitted its citation; visual UI verification, actual UI screenshots, recordings and timed rehearsals are missing. A final visual readiness check on the actual presentation laptop remains essential.
