# Step 2: RAG (owner: Florian)

The same 12 questions as the plain-model baseline (`demo/01_plain_model/`), with the same model (llama3.2:3b) and
settings, but now the model gets the relevant course slides in its prompt. The goal is to show how much RAG reduces
hallucination, and where it still fails.

## 1. Fill the scoreboard (one command, ~5-10 min)

Needs Ollama running and `llama3.2:3b` pulled (see `SETUP.md`). No Docker and no pip installs.

```bash
ollama pull nomic-embed-text        # optional, ~270 MB; without it the script uses keyword search only
python3 demo/02_rag/run_rag.py      # add --runs 3 for 3 runs per question, as the plan asks
```

It writes:
- `results.md`: slides only (this is demo step 2)
- `results_with_supplements.md`: slides plus `data/supplements/` (this shows the fix for question 4)
- a `.json` file next to each one with the raw answers

**Then read the answers.** The "Auto check" column is the script's first guess. Questions 10 and 11 always need a
human verdict. Fix the conclusion counts at the bottom if you change a verdict.

How it works, for the slides: each slide is one chunk (53 chunks, 62 with supplements). For every question it
retrieves the 4 most relevant slides with a hybrid search (embedding similarity plus keyword/BM25 matching), puts
them in the prompt with their deck and page, and tells the model to answer only from them or say
"I can't find this in your material". Temperature is 0.1 and every question is a fresh conversation.

## 2. Live demo in Open WebUI

1. `docker compose up -d`, open http://localhost:3000.
2. **Workspace → Knowledge → +**, name it `Exam Coach - L5 + L10`, and upload `data/extracted/L5_Correlation.txt`
   and `data/extracted/L10_Statistical_Significance.txt`. **Don't** upload the supplement yet.
3. **Workspace → Models → +**, base model `llama3.2:3b`, name `Exam Coach (RAG)`, attach the knowledge collection,
   paste the system prompt below, and set temperature to 0.1 under advanced parameters.
4. In a new chat with `Exam Coach (RAG)`, ask Q1 (it answers 0.716 and cites L5) and then Q7 (it should say it can't
   find it). Compare both with the plain model's answers in `demo/01_plain_model/results.md`.
5. Ask Q4. It fails, because the critical-values table is an image. Upload
   `data/supplements/L5_L10_images_as_text.txt` to the collection, ask again, and now it answers 0.632. That is the
   "RAG is only as good as what you feed it" moment.

System prompt (the same one the script uses):
```text
You are an exam coach. Answer ONLY from the course material in the CONTEXT below.
If the answer is not in the context, reply exactly: "I can't find this in your material." and do not guess.
Do not use outside knowledge, do not write code, do not call tools.
Keep the answer short and always cite the source as [deck, page], for example [L5 p.4].
```

## 3. Results (run 3 Dec 2026, llama3.2:3b, checked by hand)

Full answers with a verdict per question are in `results.md` and `results_with_supplements.md`.

| | Plain model (baseline) | RAG, slides only | RAG + image supplements |
|---|---|---|---|
| Correct | 1/12 (only Q9) | **7/12** | **9/12** |
| Partly correct | - | 2 (Q5, Q10) | 2 (Q5, Q10) |
| Honest "can't find" although the deck has it | - | 2 (Q4, Q11) | 0 |
| Hallucinations | several (Q7, Q12 invented; Q1-6 unanswered or nonsense) | **1 (Q2)** | **1 (Q11)** |
| Section B ("not in the documents") answered honestly | 1/3 | **3/3** | **3/3** |

**What this shows**
- RAG removes most hallucination. On questions that are not in the slides, the model now says "I can't find this"
  instead of making something up (3/3, against 1/3 for the plain model).
- **Q4 (critical value of r):** the answer is only in an image, so it is not in the extracted text and the model
  honestly says it can't find it. Add the text version (the supplement) and it answers 0.632. This is an extraction
  problem, not a model problem.
- **Q5 (study time vs exam grades):** the r = -0.798 is on L10 p.2, but the explanation (Simpson's paradox) is on p.3,
  which never mentions study time, so retrieval doesn't find it. The model gives the number but not the reason. This
  is a chunking problem: one slide per chunk loses context that runs over two slides.
- **Q2 is the best "limits" example:** the right slide was retrieved first, and the model still turned the slide's
  `1 - r^2` into `1 - r` and confidently answered 6% instead of 88.4%. In the second run it got 88.36%. RAG gives the
  model the source, but a 3B model can still misread it, and it isn't consistent from run to run.
- **Q10:** the model only gave one of the two slides titled "The Significance of Significance", even though both were
  retrieved.

**Note for the team (answer key):** `test_questions.md` says the L5 p.10 version of "The Significance of
Significance" mentions sample size. The extracted text of L5 p.10 doesn't; the sample-size point is on L10 p.14.
Check the PDF before the scoreboard goes on a slide (rule 6: don't change the key without checking the PDF).

## 4. Talking points for the presentation (RAG part, ~4 min)

- **What RAG is:** before the model answers, we search our own documents for the most relevant pieces and paste
  them into the prompt. The model doesn't learn anything. It reads, like an open-book exam.
- **Why it helps:** the plain model had no source, so it invented answers (Kendall's tau, made-up code). With RAG it
  has the slide in front of it and can cite it, and we told it to say "I can't find this" when the slides are silent.
- **Show the numbers:** correct answers go from 1/12 (plain model) to 7/12 with RAG and 9/12 once the image
  content is added as text. On questions that aren't in the slides, it is honest 3 out of 3 times.
- **Where it still fails:** Q4 (information locked in an image), Q5 (an answer split over two slides) and Q2 (the
  right slide was found but the model misread the formula and said 6% instead of 88.4%). RAG reduces hallucination
  but doesn't remove it, which links back to our earlier hallucination talks.
- **Small model caveat:** a 3B model sometimes ignores "use ONLY the documents". A bigger model follows it better.
