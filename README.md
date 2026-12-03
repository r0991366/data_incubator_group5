# Exam Coach (Data Incubator, group 5)

## Presentation handoff — 3 December 2026

Start with [presentation/HANDOFF.md](presentation/HANDOFF.md), [final verification status](presentation/PROJECT_STATUS.md), and [results](presentation/RESULTS_SUMMARY.md). Historical teammate results remain under `demo/`; fresh controlled results are under `presentation/results/`. No PowerPoint replacement was created.

Windows demo startup (Ollama and Docker Desktop must be running):

```powershell
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
.\scripts\start-demo.ps1
python scripts/smoke.py
# First-time private knowledge/preset setup:
python scripts/configure_webui.py
```

Open http://localhost:3000. The API setup creates a local presenter account and stores its generated login credentials only in the Git-ignored `.runtime/webui-login.json` JSON file. Keep that file private. Select **Exam Coach - RAG** or **Exam Coach - Quiz**. Verify the course knowledge attachment in a fresh chat. Browser automation was unavailable, so visual UI checks remain manual.

For fresh evaluation: `python scripts/evaluate.py` (existing raw files are resumed, not overwritten). For actual MCP: see [demo/04_mcp/README.md](demo/04_mcp/README.md). Stop the container with `.\scripts\start-demo.ps1 -Stop`; never use `down -v` on the demo volume.

A local "Exam Coach" built with Open WebUI, RAG and MCP on top of Ollama. It answers questions and quizzes you
using only your own course material, and we use it to show how far RAG reduces hallucination (and where it doesn't).

## Where to find what

| File | What's in it |
|---|---|
| [PROJECT_PLAN+CONTEXT.md](PROJECT_PLAN+CONTEXT.md) | **Start here.** Context, the idea, demo script, decisions, task plan, evaluation and risks. The source of truth for the project |
| [SETUP.md](SETUP.md) | How to install and run the local stack (Ollama + Open WebUI via Docker) |
| [test_questions.md](test_questions.md) | The test set with answer key and scoring rules |
| [docker-compose.yml](docker-compose.yml) | Runs Open WebUI (pinned version) |
| `data/` | Course material: original PDFs, extracted text and hand-written supplements |
| `scripts/` | Helper scripts (e.g. PDF to text extraction) |
| `demo/` | Material per demo step |

## Quick start

```bash
# Ollama must be installed and running on the host first (see SETUP.md)
docker compose up -d
# then open http://localhost:3000
```
