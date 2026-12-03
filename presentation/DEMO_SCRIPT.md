# One-operator live demo script

## Before the audience arrives

1. Connect power; prevent sleep for the presentation duration. Close private windows and notifications before sharing.
2. Open PowerShell in the repository. Run `ollama list`, `Invoke-RestMethod http://localhost:11434/api/version`, `docker compose ps`, and `docker compose up -d` if needed. Confirm `http://localhost:3000` loads. A CLI model listing alone does not validate inference or WebUI connectivity.
3. Use **qwen2.5:3b**, the fresh benchmark model: temperature 0.1, context 4096, seed 42. The Python benchmark capped responses at 384 generated tokens. Florian's historical `llama3.2:3b` results are separate evidence. Do not switch silently.
4. Open four tabs/windows: Open WebUI, `presentation/results/` report/raw responses, original PDFs, and this script. Pre-open the chosen PDF pages. Keep the final score chart ready.
5. In WebUI verify the original-text knowledge collection contains only the two extracted lecture texts. The supplement belongs to a separately named collection/preset. Do not index `test_questions.md`, result files, prompts containing answer keys, or this presentation directory.
6. API-verified preset names are **Exam Coach - RAG** and **Exam Coach - Quiz**. The latter uses live-v2, a separate intervention from benchmark C. Explicitly attach **Exam Coach - Original L5 + L10** in the chat. The saved API setup verifies both original text files, but visual browser access was unavailable; verify the UI controls locally before presenting. Private local login details are in ignored `.runtime/webui-login.json`.
7. Test a new plain chat, a grounded answer with a visible source, one quiz round and MCP once if integrated. Preload model weights. If any test fails, use the corresponding labelled saved evidence; do not improvise settings during the main comparison.

## 0:00–4:00 — opening

Say: “Last time we discussed hallucinations. Today we test a practical response: give a local model our course material, check its answers, and then let it access one controlled external tool.”

Say: “Ollama runs an already trained language model. Open WebUI is the interface. We did not train a foundation model. RAG finds passages before generation; it does not teach the model new weights.” Show `plain.svg` then `rag.svg`.

## 4:00–8:00 — A, plain model

Click **New Chat**, select the evaluated base model, remove knowledge attachments, disable tools/web search and ensure no preset adds course context. Start a fresh conversation. Keep temperature matched to evaluation.

Type exactly:

> We are studying Steven Skiena's Data Science lecture slides (L5 Correlation, L10 Statistical Significance).
>
> At which values of Pearson r does the deck say effects are small, medium and large?

Read what it actually says. Say: “This model has no copy of our slides in this conversation. A plausible answer may follow general conventions rather than this course. We score it against the original page.” Do not announce that the answer will be wrong. If this case was not a useful contrast in the final run, use the strongest **recorded** A/B pair selected in the final report with identical question wording.

If the UI stalls more than about 30 seconds, say “I’ll show the saved run with the model and settings displayed,” and open that run's actual raw response/screenshot. Do not present supplied teammate results as freshly executed evidence.

## 8:00–13:00 — B, original extracted-text RAG

Click **New Chat**, select the verified RAG preset/attach the original-text collection. Ask exactly the same question. Open its citation/source panel and locate L10 p.15 in the original PDF. Say: “The system retrieved this passage. Now assess whether the answer follows it. A citation label by itself is not proof.” Show the actual retrieved passage from the evaluation record if WebUI does not expose it.

Select **Exam Coach - RAG** and explicitly attach **Exam Coach - Original L5 + L10**. The API smoke with an explicit attachment returned 0.716 with supporting source text; a bare API call refused. Native WebUI uses its own chunking and local nomic embeddings, distinct from Florian's page-level BM25 benchmark.

The saved fresh benchmark's strongest Q3 contrast is **A versus C**, not A versus B: B often produced only a citation, whereas C used the same BM25 retrieval with the coach prompt and gave the course thresholds. Show `results/raw_responses/A_Q03_1.json`, `B_Q03_1.json` and `C_Q03_1.json` to make that distinction visible. If WebUI uses its own native RAG, describe it as a separate live demonstration rather than the measured terminal experiment.

For a simple source lookup also ask in a fresh grounded chat:

> What Pearson r does the deck give for smoking and mortality rate?

The answer key expects 0.716 at L5 p.4; treat the live model response as observed, not guaranteed. Point out Florian's implementation: one slide per chunk, top four, hybrid embedding/BM25 retrieval. WebUI's native retrieval settings can differ; disclose that if the displayed interface uses native RAG rather than Florian's runner.

## 13:00–16:00 — limits and separate supplement intervention

Ask in a fresh original-text RAG chat:

> What is the critical value of r (two-sided) for N=10 at the 0.05 level?

Open L5 PDF p.8 and the extracted-text counterpart. Explain that the numeric table is in an image. An honest refusal is a missed answer but not a hallucination. If the model happens to calculate/recall 0.632, explain that the number's correctness does not demonstrate retrieval from the image. Inspect the citation.

Show the actual separate supplemented Python result `results/raw_responses/S_Q04_1.json` next to `B_Q04_1.json` and the PDF. Explain “We changed the input representation. This is an additional intervention, not the original-text RAG score.” The prepared WebUI collection contains only the original two texts; no supplemented UI collection is claimed. Use the saved real result instead of configuring a new collection live.

If a stronger genuine failure was reproduced, show that instead. The supplied Florian record contains Q2 answering 6% despite retrieving L5 p.6; label it as a supplied recorded run unless independently reproduced. Show source and answer side by side, rather than asking the model to fail on demand.

An additional genuine native WebUI failure is saved in `results/webui_smoke.json`: the question “When is the exam, and how are the grades weighted?” generated invented grade-weighting claims based on unrelated study-time material, with a source marker. Say: “This is an actual separate WebUI smoke failure, not part of our controlled 48-response scoreboard. A citation marker did not make these claims supported.” Show the saved unedited answer rather than relying on it recurring live.

Explain the diagnosed configuration conflict: the pinned version's default retrieval template allowed answering from model knowledge when sources lacked an answer. Its original settings are saved. A supported template repair enforces course-only evidence. The latest repaired smoke (`webui_smoke_20261203T001543Z.json`) correctly refused the schedule question and returned 0.716 with a valid supporting citation. An intermediate repaired run cited an invalid ID; preserve that limitation rather than presenting the repair as a universal guarantee.

## 16:00–20:00 — C, Exam Coach

Select **Exam Coach - Live Quiz (8B)** and explicitly attach **Exam Coach - Original L5 + L10** in a fresh conversation. Say: “This live coaching intervention uses dolphin-llama3:8b. Our controlled A/B/C/S scoreboard stays on Qwen; this is a separate demonstration.” Type:

> Quiz mode: ask one generated question about coefficient of determination. Wait for my attempt.

The saved final trial asked what R-squared estimates and waited. Read what actually appears live. Give the exact tested attempt:

> My answer: The coefficient of determination is r squared. If r is 0.94, then r squared is 0.8836, so about 88.4 percent of the variance is explained.

The latest saved feedback correctly said “Correct” and explained 88.4%, but **omitted a citation** (`results/webui_live8b_quiz_20261203T001706Z.json`). Say: “The explanation is right, but the source is missing. We still have to inspect sources.” An earlier successful run cited **L5 p13**, the causation slide; preserve it as a separate failure (`...001356Z.json`). API repeat command: `python scripts/test_webui_live_coach.py`.

Say: “These are generated sample questions, not authenticated past exam questions.” Ask the out-of-scope question only if time allows:

> When is the exam, and how are the grades weighted?

Expected rubric behaviour is to acknowledge missing course evidence. A failure is an honest observation to discuss, not something to conceal. Use actual saved correct/partial/incorrect/out-of-scope quiz transcripts for backup.

Coach mode is **partially working**, not fully compliant. The original prompt leaked answers; v2 and the repaired native template improved behaviour, but Qwen still repeated questions and partial-answer grading remains unreliable. The final larger-model example succeeded semantically while citing the wrong page. Use `demo/03_exam_coach/TRANSCRIPTS.md` and `DOLPHIN_TRANSCRIPTS.md` for other outcomes; do not retry until an attractive result appears. None of these post-benchmark repairs changes benchmark C's score.

## 20:00–27:00 — D, MCP

Show `mcp.svg`. Say: “This part needs information outside the uploaded documents. MCP is the protocol connecting a client to a tool server; it is not another language model.”

Use the tested external question and tool in `demo/04_mcp/`:

> Consult the live NIST autocorrelation handbook page. In its LEW.DAT example, what is the autocorrelation at lag 5? Cite the URL.

Start the host-only endpoint before the talk if not already running:

```powershell
.\.venv-mcp\Scripts\python.exe demo/04_mcp/server.py --transport streamable-http
```

The saved native **Exam Coach NIST reader** connection was API-verified. In a fresh base-model `qwen2.5:3b` chat, enable that tool connection and ask the exact question above. Inspect its actual tool event and final source. The UI controls still need a local visual check. To rerun the proven native saved-chat workflow from PowerShell, use `python scripts/webui_mcp.py`.

For a reliable recorded native backup after the verified restart, open **http://localhost:3000/c/6263f740-9aaa-4cf8-a205-657ce6aaee35**. The saved API trace `demo/04_mcp/evidence/webui_mcp_20261203T001527Z.json` proves a completed `function_call` with `tool_type: mcp`, live tool data, and final -0.90 answer **with the NIST URL**. Show that it is a saved successful run, not a fresh call. Earlier direct API attempts only returned a tool decision; their incomplete traces are retained.

The separate recorded SDK run `demo/04_mcp/evidence/run_20261202T235343Z.json` shows actual MCP initialization, discovery, native model request and returned live text. It answered -0.90 but omitted the requested URL. Keep that difference visible rather than conflating the two runs.

Follow `demo/04_mcp/README.md` for the separate stdio CLI command. Native WebUI backend integration is verified, while visual UI operation is not. Say which surface is on screen. Show: question → tool choice → exact arguments → server response → final answer → source. Inspect the trace; do not infer a tool call from the answer alone. The table value is external to the uploaded lecture collection.

If the live tool fails, open the saved native conversation/JSON trace and call it a **recorded successful MCP invocation**. If using `evidence/nist_autocorrelation_saved.html` or `.txt` alone, call it a **manual saved-page fallback**, not an MCP execution. State that native backend execution worked and visual UI checks were unavailable during completion. Use remaining time to compare RAG and MCP rather than debugging live.

## 27:00–35:00 — results and limits

Open the final report/chart. State model, settings, run count and denominator before interpreting differences. Explain that uncertainty counts as correct only where the documents lack the answer; a refusal for an answerable question is still a miss. Keep technical failures distinct. Do not add MCP task outcomes into the 12-question document benchmark.

Current fresh strict scores are A 2/12, B 4/12, C 7/12 and S 5/12, based on agent semantic review with human confirmation pending. Q11's refusal scoring is ambiguous; accepting those safe refusals would yield B 5/12 and C 8/12. Say this explicitly rather than presenting a single unquestioned percentage. No numerical MCP result belongs in this chart.

Show one extraction failure, one retrieval or ambiguous-title case, and one generation/citation failure only where supported by actual evidence. “RAG reduces one source of uncertainty but can still retrieve incomplete text or misread a correct passage.” If no failure was reproduced in a condition, state that fact; the small test set cannot prove universal reliability.

## 35:00–40:00 — conclusion

Give credit: existing course material/setup/baseline work and Florian's Python RAG experiments. State what was reused and what completion work was verified. Close with the observed findings rather than an invented percentage improvement.

## 40:00–45:00 — questions and buffer

Keep one operator at the keyboard; other speakers can narrate sections using `PRESENTER_NOTES.md`. Avoid a new tool configuration or a new model during questions. If asked something outside the sources, model appropriate uncertainty yourself.

## Recording fallback preparation

If no recordings exist, use Windows Snipping Tool screen recording or the laptop's installed recorder before the session. Record each demo separately (about 1–2 minutes), hide private tabs/tokens, include configuration and citation/tool trace, and save in `assets/recordings/`. Re-open every recording to check sound, legibility and playback. Label video model, date, run and live/recorded status. A recording instruction is not an available recording.
