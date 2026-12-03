# Actual architecture and verification boundaries

The SVGs in `assets/diagrams/` are presentation assets. They distinguish actual backend/API evidence from missing visual UI verification. A working endpoint does not imply perfect model behaviour or an available screenshot.

## Plain interaction

`User / fresh question → Ollama / local chat model → response`

No retrieved documents, attachments, external tools or earlier answers belong in condition A. A UI can mediate this, but the model call must remain free of those additions.

## Florian's implemented RAG

`Extracted lecture texts → split on form-feed → one slide per chunk → BM25 + local embedding vectors → top four slides → source-labelled context + question + grounding prompt → Ollama → answer`

Defaults: `llama3.2:3b`, `nomic-embed-text`, 0.1 temperature, 4096 context. Hybrid ranking averages normalized BM25 and cosine scores. Missing embeddings trigger a disclosed BM25 fallback. Original-text and supplementary-image-text conditions are separate runs. Read the actual metadata for any changed model or settings.

This program does not call Open WebUI and does not ingest the answer key. WebUI's native Knowledge ingestion is a separate retrieval implementation and may use a different embedding model/chunking. Never label its output as Florian's exact hybrid pipeline without an actual integration.

## MCP workflow

`Question → local model requests tool → MCP client/compatible bridge → read-only educational MCP server → allowlisted web page → tool result → model answer + source`

This workflow ran through the official MCP SDK, using stdio transport, and the local model selected `fetch_nist_autocorrelation` before answering. The saved trace is `../demo/04_mcp/evidence/run_20261202T235343Z.json`; a separate Streamable HTTP initialization/list/call smoke is also saved. The tool fetched the fixed NIST autocorrelation page and returned its text; the model correctly answered the LEW.DAT lag-5 value as -0.90 but omitted the requested URL citation.

Native Open WebUI execution is now independently verified by `../demo/04_mcp/evidence/webui_mcp_20261203T000510Z.json`: a saved conversation contains a completed `function_call` with `tool_type: mcp`, live tool data, and the correct final answer including the NIST URL. This proves backend execution, not visual inspection. Earlier incomplete API attempts are retained. Tool output is untrusted content, not system instructions. No unrestricted shell, filesystem or administrative tool is available.

## Complete Exam Coach

`Open WebUI → coach instructions + conversation + retrieved local material → Ollama → question / feedback with citations`

Optional MCP external retrieval supplies evidence outside the local collection only after a real tool invocation. Keep the question-attempt-feedback conversation intact for interactive testing, but use fresh conversations across independent benchmark questions. Persisting a preset, attaching knowledge, generating a response and checking feedback are different verification steps.

Florian's runner and Open WebUI both connect to native Ollama; they are not automatically connected to each other. WebUI v0.13.5 is operational and its backend was tested with native Ollama `nomic-embed-text` embeddings, the original-text knowledge collection and two presets. The RAG lookup returned 0.716 with a source marker, but the out-of-scope schedule smoke hallucinated grade-weighting claims. Coach feedback also remains imperfect. These API smoke observations are separate from the 48-response controlled Python benchmark.

The native default retrieval template allowed model-knowledge fallback, conflicting with course-only operation. Its captured original and native top-k10/chunk1024/overlap100 settings are preserved. A supported template repair now requires course evidence and distinguishes a new quiz from grading an attempt. The final native factual/source and refusal smoke passed; Qwen quiz feedback remained unreliable. A third live preset on `dolphin-llama3:8b` completed a two-turn semantic quiz but omitted its citation in the latest run; an earlier trial cited the wrong slide. It is a separately labelled live intervention, not the Qwen benchmark-C condition. Restart preservation and native MCP execution after restart also passed, with evidence indexed in HANDOFF.md.

## Editable Mermaid sources

Each diagram also has standalone SVG and PNG versions. Regenerate SVGs with `python presentation/assets/diagrams/generate_diagrams.py` from the repository root. PNGs are rasterized from the same SVGs, not screenshots.

```mermaid
flowchart LR
  U[Fresh benchmark question] --> O[Ollama: qwen2.5:3b]
  O --> A[Unedited answer and timing]
```

```mermaid
flowchart LR
  T[Original extracted L5 and L10] --> P[Split on form-feed: slide chunks]
  P --> R[Florian retrieval: hybrid or disclosed BM25]
  Q[Question] --> R
  R --> K[Top four source-labelled chunks]
  K --> G[Grounding prompt and question]
  G --> O[Local Ollama generation]
  O --> E[Answer, passages, timing and scoring]
```

```mermaid
sequenceDiagram
  participant U as Presenter
  participant L as Ollama local model
  participant C as Official MCP SDK client
  participant S as Read-only MCP server
  participant N as Fixed NIST HTTPS page
  C->>S: initialize and tools/list
  U->>L: External-information question + discovered tool schema
  L->>C: Native tool request
  C->>S: tools/call fetch_nist_autocorrelation
  S->>N: GET allowlisted page
  N-->>S: Live educational HTML
  S-->>C: Source URL + untrusted page text
  C->>L: Tool response
  L-->>U: Answer (citation compliance checked separately)
```

```mermaid
flowchart LR
  S[Student question or attempt] --> W[Open WebUI - API verified, visual UI unchecked]
  P[Coach system prompt] --> W
  K[Native Knowledge RAG - distinct from Florian runner] --> W
  W --> O[Native Ollama local model]
  O --> F[One question or constructive feedback]
  M[Optional actual MCP external tool] --> O
  R[Florian Python runner] --> O
```
