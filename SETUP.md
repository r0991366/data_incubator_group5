# Setup: running the local stack (Ollama + Open WebUI)

How to get the Exam Coach stack running on your laptop. For the project context, plan and decisions, see
[PROJECT_PLAN+CONTEXT.md](PROJECT_PLAN+CONTEXT.md).

**Ollama runs natively, Open WebUI runs in Docker.** Docker on macOS cannot use the Apple GPU, so do not use the
bundled "Open WebUI + Ollama" image.

Everything here is **free**. Models run on your own laptop. You never need to pay or add credits.

## Prepared Windows laptop — current verified configuration, 3 December 2026

This section supersedes the older model/default-embedding suggestions below for the prepared presentation laptop. Windows 11 Pro, 32 GiB RAM, RTX 4070 Ti SUPER 16 GiB VRAM, native Ollama 0.40.19 and Docker Desktop were inspected. The pinned Open WebUI image remains `v0.13.5`. The selected chat model is `qwen2.5:3b`; the selected embedding model is native Ollama `nomic-embed-text` (768-dimensional vectors). Chat parameters used in the controlled benchmark are temperature 0.1, context 4096, seed 42, maximum 384 generated tokens.

Open PowerShell in the repository:

```powershell
Set-Location 'C:\Users\Admin\Documents\1.Workspace\Projects\data_incubator_group5'
ollama list
Invoke-RestMethod http://localhost:11434/api/version
.\scripts\start-demo.ps1
python scripts/smoke.py
```

Start the installed Ollama app and Docker Desktop first if either service is stopped. The start script checks availability and starts the pinned container; it does not install software. Open **http://localhost:3000**. The service is bound only to `127.0.0.1`; authentication remains enabled. A private local presenter account and password have already been created. Retrieve them locally from **`.runtime/webui-login.json`**, which is ignored by Git. Do not copy this file into presentation assets, messages or screenshots. It is not a Docker environment file. On a new laptop, the helper below can create the first local account on a fresh instance; it is not an account-recovery tool for an unrelated existing installation.

The saved collection **Exam Coach - Original L5 + L10** contains only the two original extracted lecture texts. The saved presets are **Exam Coach - RAG** (`exam-coach-rag`) and **Exam Coach - Quiz** (`exam-coach-quiz`), based on `qwen2.5:3b`. The Quiz preset uses the separately tested `demo/03_exam_coach/system_prompt_live_v2.txt`. Attach the original-text collection explicitly in the chat. The tested API call with an explicit collection attachment returned r=0.716 with supporting source text; a bare API call relying solely on preset metadata refused. Do not upload `test_questions.md`, result files or answer-bearing presentation material into Knowledge.

An additional **Exam Coach - Live Quiz (8B)** preset (`exam-coach-live`) uses the already-installed `dolphin-llama3:8b`. It is a separately labelled post-benchmark live intervention. The latest tested two-turn R-squared quiz waited for an attempt and correctly graded it, but omitted a citation (`presentation/results/webui_live8b_quiz_20261203T001706Z.json`). An earlier successful interaction cited the wrong slide (`...001356Z.json`). Use it as the interactive example while showing the citation limitation; do not attach the Qwen benchmark-C score to it. Reproduce the latest trial with `python scripts/test_webui_live_coach.py`.

Backend configuration and verification commands:

```powershell
# New laptop only if needed; downloads must finish before the presentation.
ollama pull qwen2.5:3b
ollama pull nomic-embed-text

# Idempotent setup helper: local account, local embeddings, original texts and presets.
python scripts/configure_webui.py

# Actual API smoke; inspect reported behavioural failures, not just process exit.
python scripts/verify_webui.py

# Controlled Python benchmark, separate from Open WebUI's native retrieval.
python scripts/evaluate.py --model qwen2.5:3b --configs A,B,C,S --runs 1
```

The evaluator resumes saved per-question files; that is not a fresh repetition. Preserve the existing raw evidence before designing another experiment. Florian's original runner writes its own default historical-result locations, so use the wrapper for the fresh comparison. The main 48-response experiment uses his explicit BM25 retrieval mode; a separate hybrid smoke uses actual local embeddings. Native WebUI ingestion/chunking differs from Florian's page-level runner. These conditions must not be mixed into one scoreboard.

Operational does not mean behaviourally reliable. The pinned version's default RAG template explicitly allowed answering from model knowledge when sources lacked an answer, conflicting with the course-only preset. Its exact original text/settings are preserved in `presentation/results/webui_retrieval_settings.json`. The helper now applies `demo/03_exam_coach/webui_rag_template.txt` through the supported retrieval configuration endpoint. This native intervention leaves the frozen Python benchmark untouched.

Before that repair, the schedule/grade-weight query produced unsupported weighting claims despite a citation (`webui_smoke.json`). After repair it refused, while the correct 0.716 response had an invalid source ID; Qwen quiz feedback still repeated a question (`webui_smoke_20261203T001233Z.json`). The latest larger-model trial correctly graded the two-turn quiz but omitted a citation (`webui_live8b_quiz_20261203T001706Z.json`); the earlier `...001356Z.json` run cited the wrong slide. Partial-answer grading and citation reliability remain limited. Browser access to this host UI was unavailable, so API execution is verified but visual clicking and screenshots still need a presenter check.

The final repaired native smoke (`webui_smoke_20261203T001543Z.json`) passed factual/source checking and missing-schedule refusal. Qwen quiz feedback still repeated the question. Use the named 8B preset and exact tested R-squared sequence in `presentation/DEMO_SCRIPT.md` for the live quiz; inspect its omitted citation openly and retain the earlier wrong-slide run as separate evidence.

### MCP endpoint and demonstration

The native WebUI **Exam Coach NIST reader** connection has already been saved. It uses Streamable HTTP at `http://host.docker.internal:8765/mcp` from the container, forwarding to the host-only endpoint `http://127.0.0.1:8765/mcp`. Start its server in a separate PowerShell terminal:

```powershell
.\.venv-mcp\Scripts\python.exe demo/04_mcp/server.py --transport streamable-http
```

For a new laptop, first create the isolated environment with `uv venv --python 3.11 .venv-mcp`, then install `uv pip install --python .venv-mcp/Scripts/python.exe -r demo/04_mcp/requirements.txt`. Keep the server running for the native WebUI tool. No proxy or cloud LLM is used. It exposes only one read-only tool for a fixed NIST educational URL, with no arbitrary URL, filesystem or shell access.

```powershell
# Native saved-chat WebUI execution, with genuine tool trace and final source URL.
python scripts/webui_mcp.py

# Separate reliable terminal MCP demonstration; starts its own stdio server.
.\.venv-mcp\Scripts\python.exe demo/04_mcp/run_demo.py --model qwen2.5:3b
```

Ask: **Consult the live NIST autocorrelation handbook page. In its LEW.DAT example, what is the autocorrelation at lag 5? Cite the URL.** The saved native run answered -0.90 with URL after a completed MCP call. Open the saved chat after login: http://localhost:3000/c/d0331361-bd77-4fd6-a821-9441ef21e815. A fresh live response may differ. The earlier SDK run omitted the requested URL; both outcomes are preserved. See `demo/04_mcp/README.md` for exact evidence and manual-fallback labels. The educational web fetch requires internet; local course RAG and inference do not use cloud LLM services.

Latest successful native MCP replay after restart: http://localhost:3000/c/6263f740-9aaa-4cf8-a205-657ce6aaee35, evidence `demo/04_mcp/evidence/webui_mcp_20261203T001527Z.json`. Prefer this latest saved conversation for playback.

### Shutdown and recovery

```powershell
.\scripts\start-demo.ps1 -Stop
# Or: docker compose down
# Restart: .\scripts\start-demo.ps1
docker compose logs --tail 80 open-webui
```

Stop the MCP terminal with Ctrl+C. Named volumes, users, chats and knowledge remain across normal stop/start. **Do not run `docker compose down -v`**: it deletes that application data. See `presentation/TROUBLESHOOTING.md` and final `presentation/PROJECT_STATUS.md` for actual restart verification and remaining limitations.

An actual stop/down and startup was verified: health returned after 35.201 seconds; the account, original collection, both core presets and MCP connection survived without volume deletion (`presentation/results/restart_smoke.json`). The experimental 8B preset was created later and is not included in that preservation check. Private JSON credentials initially named `.env` caused a real Compose dotenv parsing error; the corrected filename is `.runtime/webui-login.json`.

## First-time setup

### 1. Install Ollama
Download it from https://ollama.com and start it. Check that it runs:
```bash
curl localhost:11434/api/version
```

### 2. Turn off Ollama cloud models (recommended)
Ollama also offers cloud models (names ending in `cloud`). These run on ollama.com, need a paid plan, and break
our "everything local" rule. If you chat with one by accident, you get a "you need to pay" message. To switch them off:
```bash
launchctl setenv OLLAMA_NO_CLOUD 1      # macOS; repeat after every reboot
```
Then quit Ollama and start it again. On Linux, set `OLLAMA_NO_CLOUD=1` in the Ollama service environment.
On Windows, set it as a user environment variable.

### 3. Download a model
```bash
ollama pull llama3.2:3b     # ~2 GB, runs on 8 GB laptops
ollama list                 # check it is there
```
**You can install other or bigger models if your laptop can handle them.** Browse https://ollama.com/library.
A rough guide:

| Laptop RAM | Model size that runs comfortably |
|---|---|
| 8 GB | 3-4B |
| 16 GB | 7-8B |
| 32 GB+ | 12-14B and up |

Bigger models usually follow "use ONLY the documents" better, but they are slower. Note in the scoreboard which model you used.

### 4. Install Docker
Install Docker Desktop (https://www.docker.com/products/docker-desktop) and start it.

### 5. Start Open WebUI
From the repo root:
```bash
docker compose up -d
```
The first start downloads the image and the embedding model, which takes a few minutes. Then open
**http://localhost:3000**.

### 6. First login
Create an account. It stays on your laptop, and the first account automatically becomes the admin.

### 7. Check the connection
Go to **Admin Settings → Connections**. The Ollama connection should be green. Your model should now be in the
model picker (top left). Not there? Reload the page and check that `ollama list` shows the model.

You can also pull models from inside Open WebUI: type a name in the model picker and choose **"Pull from Ollama.com"**.

## Everyday commands

| Command | What it does |
|---|---|
| `docker compose up -d` | start |
| `docker compose down` | stop (keeps users, chats, knowledge) |
| `docker compose down -v` | **wipe everything** (fresh start, e.g. before a clean scoreboard run) |
| `docker compose logs -f open-webui` | logs |

## Notes

- The version is **pinned** (`v0.13.5`) in [docker-compose.yml](docker-compose.yml) so everyone has the same RAG defaults. Change it only as a team decision.
- The completed Compose explicitly selects native Ollama `nomic-embed-text` embeddings instead of the originally documented default (`sentence-transformers/all-MiniLM-L6-v2`). Pull it with Ollama before starting. Do not enable offline mode until all required resources and real inference/retrieval have been checked.
- Cloud (OpenAI-style) connections and telemetry are off in the compose file.
- On 8 GB laptops, Docker plus a 7-8B model is tight. Use a 3-4B model there for development and run the demo on a 16 GB+ laptop.
