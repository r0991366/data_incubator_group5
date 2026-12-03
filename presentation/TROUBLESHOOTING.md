# Demo troubleshooting (Windows PowerShell)

Run commands in the repository root. Read the latest status first; do not install a different stack during the presentation.

| Symptom | Check | Recovery / honest fallback |
|---|---|---|
| Ollama unreachable | `Invoke-RestMethod http://localhost:11434/api/version` | Start the installed Ollama app. If no server owns the port, `ollama serve` runs it in a terminal. Recheck before retrying. |
| Model absent | `ollama list` | Pull the exact evaluated model before presentation. Don't silently substitute another model in a comparison. |
| Docker pipe missing | `docker version` and `docker context ls` | Start Docker Desktop and wait for engine readiness. Installed CLI alone is insufficient. Initial audit found this blocker. |
| WebUI won't load | `docker compose ps`; `docker compose logs --tail 80 open-webui` | `docker compose up -d`, then retry `http://localhost:3000`. If runtime remains blocked, show actual saved results and call UI unavailable. |
| WebUI model absent | Admin Settings → Connections; `ollama list` | Verify connection to `http://host.docker.internal:11434`. Keep browser URL separate from the container's Ollama URL. |
| Compose reports an invalid dotenv file | Inspect whether a manually created `.env` has JSON rather than dotenv syntax | The prepared login helper uses ignored `.runtime/webui-login.json`, not `.env`. Preserve private credentials locally and never paste them into logs/slides. |
| First run downloads resources | Logs and available model list | Download models and embedding cache in advance. Enable offline mode only after verified caches exist. |
| Embeddings unavailable | Florian script reports BM25 fallback | Label retriever BM25 in results. Do not claim hybrid execution. Download exact embedding model ahead of time if needed. |
| RAG source missing | Inspect attached Knowledge and file list | Use only the two extracted lecture texts for B; separate supplement condition. Re-index only if needed and rerun affected results. |
| RAG preset refuses without using its knowledge | Inspect explicit chat attachment / API `files` collection | Attach **Exam Coach - Original L5 + L10** explicitly. A bare preset API call refused, while the attached collection lookup succeeded. |
| RAG answer wrong | Inspect actual retrieved passages and source page | Classify extraction, retrieval, generation and citation separately. A prompt change requires a new labelled run. |
| Coach gives answer immediately | Inspect preset/system prompt and transcript | Record instruction-following failure; use a verified transcript for backup. Don't claim compliance because prompt exists. |
| Coach repeats a question or mishandles partial credit | Inspect the actual transcript | This occurred in testing. Treat coach as partially implemented; show saved original/v2 outcomes instead of concealing retries. |
| MCP call absent | Inspect real tool trace/config | Say unverified/failed. A saved page or manual fetch is not a successful MCP invocation. |
| Live answer differs | Compare saved run, model and settings | Keep the response, acknowledge variation, then show saved evidence with its provenance. |

Start: `docker compose up -d`. Stop container without deleting data: `docker compose stop`. Stop/remove containers while preserving named volume: `docker compose down`. **Never use `docker compose down -v` during preparation or presentation**; it deletes users, chats, knowledge and cached application data.

Do not disable authentication to fix login, expose ports publicly to fix reachability, publish secrets in screenshots, or give an MCP tool unrestricted host access. If account creation or a local login requires operator interaction, complete it before the audience arrives.

The fresh benchmark wrapper preserves Florian's supplied result files. Its default condition set is A/B/C/S and it resumes already-saved per-question outputs:

```powershell
python scripts/evaluate.py --model qwen2.5:3b --configs A,B,C,S --runs 1
```

Inspect the existing output directory before a new experiment: resuming an existing run is different from generating a new repeated run. See the evaluation report for how run IDs and scoring are stored. Service smoke check: `python scripts/smoke.py`. Convenience start: `.\scripts\start-demo.ps1`; stop without volume deletion: add `-Stop`.

For Florian's original runner only, the original extracted-only command is:

```powershell
python demo/02_rag/run_rag.py --model llama3.2:3b --embed-model nomic-embed-text --temperature 0.1 --num-ctx 4096 --top-k 4 --runs 1 --only slides
```

This writes the runner's default result files and may overwrite supplied evidence unless the completion repair adds a separate output location. Prefer the final documented evaluation wrapper/output option if supplied. Preserve historical files before manually invoking an unmodified runner.

For MCP, use the isolated environment and commands in `../demo/04_mcp/README.md`. The saved successful trace is a recorded MCP execution; the saved NIST HTML/text is only a manual page fallback. If an HTTP connection from the container fails, verify the host binding and container hostname rather than exposing the tool server publicly.
