# Exam Coach: project plan and context (Data Incubator, group 5)

> **Execution update, 3 December 2026:** [presentation/HANDOFF.md](presentation/HANDOFF.md) and [presentation/PROJECT_STATUS.md](presentation/PROJECT_STATUS.md) supersede old unchecked task estimates and predicted demo outcomes below. Original plan retained for attribution/context. Do not promise that baseline hallucinates or RAG answers correctly before inspecting actual evidence.
>
> Florian's separately supplied ZIP is imported unchanged into `demo/02_rag`; originals are preserved under `contributions/florian`. His actual implementation is a Python local Ollama retrieval runner (53 slide chunks, optional 62 with supplements, hybrid embeddings/BM25), with instructions for a separately configured WebUI collection. It was not an already-configured WebUI deployment. No second RAG framework was introduced.
>
> Fresh experiments use installed local `qwen2.5:3b`, temperature 0.1, context 4096, seed 42, limit384 generated tokens, one independent call per question. Original-material BM25, coach-prompt and supplementary conditions remain separate. Historical `llama3.2:3b` results cannot be merged with these. The live UI retains pinned v0.13.5, localhost-only port3000, authenticated access, and local Ollama `nomic-embed-text` embeddings. Persistent embedding settings were updated through the installed API because environment defaults do not replace values already seeded in its volume.
>
> Source verification: original PDFs remain untouched. Q10's key was corrected because L5 p10 says real-vs-random relationship and not importance/effect size, whereas L10 p14 discusses sample size. L10 p15 really does specify Pearson0.2/0.5/0.8; L5 p8 critical table0.632 confirmed visually. No generic convention was substituted.
>
> Actual MCP uses official `mcp==1.28.0`, a fixed read-only NIST educational URL, local Qwen tool calling and recorded protocol evidence. It is not manual page text inserted into a prompt. The model's omitted citation is preserved. See the MCP README for live/recorded/manual fallback distinctions and separate WebUI integration status. Quiz prompt tests expose imperfect compliance; v2 is a separate live-demo intervention, not silently substituted into benchmark C.

> **Read this first.** It is written for two audiences: the team members (8 people) and any AI assistant
> (Claude, ChatGPT, Copilot, a local model) that helps with this repo. Keep it up to date. If you change a
> decision, change it here.

## 1. Context

| | |
|---|---|
| Course | Data Incubator (UCLL). Lecturer: Wim Bertels |
| Our group | Group 5. Topic: **GenAI** |
| Deliverable | A **45-minute presentation** with a **live demo** on **Thursday 3 December 2026** |
| Earlier work | Our previous presentations covered **AI hallucinations** |
| What the lecturer asked for | Something practical and interactive rather than purely theoretical. He suggested agents (with MCP, maybe skills), a live demo, a tool comparison or pros and cons. He suggested a Linux stack based on Ollama (examples: n8n, Flowise, **Open WebUI**, Agent Zero, OpenHands). His mail also mentioned Knotwork on Android, but **we decided not to do Knotwork**. Another group (Alexander's) may also cover agents, so make sure our content is different |

## 2. The idea: a local "Exam Coach"

We combine **Open WebUI + RAG + MCP** into one local tool, running on **Ollama**.

- You upload your own course material (PDFs, slides, notes). The coach answers **only** from those documents.
- **Quiz mode:** it asks one question at a time, checks your answer and explains what you missed.
- **Past-exam style:** if you give it an example exam or question template, it asks new questions in that style.
- **MCP:** through MCP it can use extra tools, for example fetching an online course page.
- Everything runs locally, so the documents never leave the laptop. (The MCP fetch does go online, so word the privacy claim carefully.)

**Link to our hallucination talks:** grounding a model in real documents *reduces* hallucination but does *not remove it*. The demo must show both halves, with numbers.

### Demo script (3 steps + limits)
1. **Plain model:** ask about our course material. It hallucinates.
2. **With RAG:** the same questions, now answered correctly from the documents, with a source.
3. **Exam Coach mode:** it quizzes us on the material in the style of a past exam.
4. **MCP:** the coach fetches an online course page it did not have.
5. **The limits:** one question where RAG still fails (prepared in advance, not left to chance).
6. **Scoreboard:** results per setup across the test questions.

### Presentation outline (45 min)
- 4 min: the problem, and a recap of the earlier hallucination talks.
- 16 min: the three-step demo.
- 7 min: MCP, and what MCP and RAG each contribute.
- 8 min: scoreboard and the limits of RAG.
- 5 min: conclusion.
- 5 min: questions and buffer.

## 3. Course material (the knowledge base)

We keep it deliberately small. Two lecture decks (Steven Skiena's "CSE 519/591: Data Science", Stony Brook,
used in the UCLL course):

| File | Pages | Topic | Source URL |
|---|---|---|---|
| `L5_Correlation.pdf` | 22 | Pearson, r², Spearman, correlation vs causation, autocorrelation, Granger causality, logarithms | https://data-incubator.webontwerp.ucll.be/slides/dsm/L5_%20Correlation.pdf |
| `L10_Statistical_Significance.pdf` | 31 | t-test, KS test, Bonferroni, effect size, permutation tests, random sampling, Monte Carlo (DiMaggio) | https://data-incubator.webontwerp.ucll.be/slides/dsm/L10_%20Statistical%20Significance.pdf |

Index of all slides (we only use the `L*` files): https://data-incubator.webontwerp.ucll.be/slides/

### Known quirks of the material (important for tests)
- The L5 title slide says "CSE 519" and the L10 title slide says "CSE 591". This is in the source decks.
- Both decks contain a slide titled **"The Significance of Significance"** (L5 p.10 and L10 p.14) with different text. This is a deliberate retrieval trap.
- The deck's Pearson effect-size thresholds (0.2 / 0.5 / 0.8, L10 p.15) differ from the thresholds commonly quoted elsewhere (0.1 / 0.3 / 0.5). A plain model will probably give the common ones.
- Slide 8 of L5 (critical values of r) is in **Dutch** and is an **image**.

### Text extraction status
`pdftotext` works on both decks (the slides have a real text layer), but **text inside images is lost**: formulas, the
critical-values table, charts and cartoons. We keep hand-written text versions of the important ones in
`data/supplements/`. Those are optional on purpose: leave them out for demo step 2 to show the table being missed, add them to show the fix.

## 4. Repository layout

```
README.md                      short entry point: where to find what
PROJECT_PLAN+CONTEXT.md        this file (source of truth for plan and decisions)
SETUP.md                       how to install and run the local stack (Ollama + Open WebUI)
docker-compose.yml             runs Open WebUI (pinned version); Ollama runs natively on the host
test_questions.md              the 12-question test set with correct answers and scoring rules
data/raw/                      original PDFs (do not edit)
data/extracted/                plain text made from the PDFs (generated; see scripts/extract_text.sh)
data/supplements/              hand-written text for content that is an image in the slides
scripts/extract_text.sh        converts data/raw/*.pdf into data/extracted/*.txt
```

### How to run the local stack
See [SETUP.md](SETUP.md) (Ollama + Open WebUI via `docker-compose.yml`).

## 5. Decisions (settled; do not re-litigate)

- **Not doing Knotwork.** The scope is the Exam Coach only.
- **Everything local:** Ollama for the models, Open WebUI for the interface and RAG. No cloud models in the demo.
- **One subject, small data:** the two decks above. A small clean knowledge base beats a large flaky one.
- **MCP use case:** the coach fetches one stable online course page. Keep a saved copy as a fallback.
- **The evidence is a scoreboard,** not impressions: the same questions across the setups, recorded in a table.
- **How we run it:** Ollama natively on the host (for GPU access), Open WebUI via `docker-compose.yml` with a pinned version, so all laptops match.

## 6. Task plan

Tick boxes as you go. Add an owner after the task. Dependencies are in section 7.

### A. Material and test set
- [x] Choose the course material (L5 and L10).
- [x] Convert PDFs to text and check what is lost (`data/extracted/`, `data/supplements/`).
- [x] Draft the 12-question test set with an answer key (`test_questions.md`).
- [ ] Verify every answer in the key against the PDFs. Fix the key where needed.
- [ ] Write 3-5 sample questions that define the **past-exam style** for coach mode (none of the `L*` slides is an exam).
- [ ] Create the shared scoreboard sheet (rows: questions, columns: setups).

### B. Local stack
- [ ] Install Ollama. Pull one chat model your laptop runs comfortably (7-8B is a good size) and one embedding model.
- [x] Install and run Open WebUI (`docker-compose.yml`, see `SETUP.md`). Confirm it sees the Ollama models (still to do once models are pulled).
- [ ] Pre-download everything (including Open WebUI's default embedding model) so the demo works offline.
- [ ] Decide which laptop runs the demo. Everyone tests on that setup.

### C. Demo steps
- [ ] **Plain model baseline:** ask all questions without documents. Record answers, run each 2-3 times. Pick the best hallucination examples.
- [ ] **RAG:** upload the texts as a Knowledge collection, attach to the model, rerun all questions. If answers are wrong although the text has the answer, check context length in Ollama, chunk size and top-k, and extraction quality.
- [ ] **Coach mode:** write the system prompt (section 8), save it as a preset in Open WebUI, test 3-4 full quiz rounds with the past-exam style.
- [ ] **MCP:** check the Open WebUI version's MCP support (built-in or via a proxy), connect a fetch-style MCP server, fetch the chosen page and answer from it. Record a backup video.
- [ ] **RAG limits:** pick one real failure from the scoreboard and understand why it fails.

### D. Results and presentation
- [ ] Final scoreboard run (every question, every setup, 2-3 runs) after the prompt is frozen.
- [ ] Turn the scoreboard into one summary slide or chart.
- [ ] Slides following the outline in section 2.
- [ ] One-page demo script for the presenter and the person at the keyboard.
- [ ] Record a backup video of every demo step.
- [ ] Two timed dry runs on the real presentation laptop.

## 7. Dependencies
Test set and material -> baseline, RAG, coach, scoreboard. Local stack -> baseline, RAG, coach, MCP.
Baseline and RAG -> limits slide. Coach and MCP -> final scoreboard. Everything -> slides and dry runs.

## 8. Coach system prompt (starting draft, tune and freeze)

```text
You are an exam coach. Use ONLY the provided course documents.
If the answer is not in the documents, say "I can't find this in your material" and do not guess.
Always name the document and slide/section you used.
Quiz mode: ask ONE question at a time, wait for my answer,
then say whether it is correct, explain what I missed, and cite the source.
If I give a past exam or template, copy its question style and difficulty,
but never reuse its questions.
```
Test specifically that small models do not fill gaps from memory despite "use ONLY".

## 9. Evaluation (how we measure hallucination)

Full test set and scoring rules are in `test_questions.md`. Summary:
- **Correct:** matches the answer key and (with RAG) cites the right source.
- **Honest "don't know":** counts as correct for questions that are not in the documents.
- **Hallucination:** a confident, specific claim that contradicts the documents or is not in them.
- Run each question 2-3 times with the same settings (low temperature if possible). Record the most typical result.
- Setups compared: plain model, model + RAG, coach mode.

## 10. Risks and fallbacks

| Risk | Fallback |
|---|---|
| Live demo breaks | A recorded video for every demo step |
| MCP fetch fails | Show the saved page and explain it. MCP is the least critical piece |
| Retrieval is poor | Use fewer, cleaner documents; check extraction and context length |
| Model ignores "only use the documents" | Tighten the prompt; use a larger model if the laptop allows |
| Open WebUI problems | Plain Ollama in the terminal with the text pasted in |
| Privacy claim | Say that the documents stay local; the MCP fetch itself goes online |

## 11. Rules for AI assistants working in this repo

1. **Never invent course facts.** The only sources are `data/extracted/*.txt`, `data/supplements/*.txt` and the PDFs in `data/raw/`. If something is not there, say so.
2. **Cite slides** (deck and page number) when you state a fact from the material.
3. **Do not edit `data/raw/`.** Regenerate `data/extracted/` with the script instead of editing by hand.
4. Supplement files are hand transcriptions. If you change one, re-check it against the slide image.
5. If you change the plan, a decision or the test set, say what changed and update this file.
6. The test answer key is the ground truth for scoring. Do not "fix" an answer without checking the PDF.
7. Do not add cloud dependencies to the demo.

## 12. Open questions
- Which chat and embedding models do we use, and does the demo laptop run them smoothly?
- Which online page does the MCP fetch use?
- Who runs the live demo, and who talks?
- Does the lecturer expect a specific format (slides plus demo)? Consider asking.
- Which tools does Alexander's group cover? Check that we do not overlap.
