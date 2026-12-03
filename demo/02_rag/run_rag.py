#!/usr/bin/env python3
"""
RAG run for demo step 2 (Exam Coach, group 5).

Asks the 12 questions from test_questions.md to llama3.2:3b (same model and settings as the
plain-model baseline), but now with the course slides retrieved and put in the prompt.
Writes the filled-in results to demo/02_rag/results.md.

It does two passes, matching the demo script:
  pass 1  slides only (data/extracted)          -> results.md
  pass 2  slides + image supplements             -> results_with_supplements.md
Pass 2 shows the fix for question 4 (the Dutch critical-values table is an image).

Needs only Python 3 (no pip installs) and Ollama running on this laptop.

Usage, from the repo root:
  python3 demo/02_rag/run_rag.py                 # both passes, 1 run per question
  python3 demo/02_rag/run_rag.py --runs 3        # 3 runs per question (what the plan asks for)
  python3 demo/02_rag/run_rag.py --retriever bm25   # skip the embedding model
"""

import argparse
import json
import math
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
OLLAMA = "http://localhost:11434"

# Same context sentence the baseline used (demo/01_plain_model/README.md)
CONTEXT_LINE = ("We are studying Steven Skiena's Data Science lecture slides "
                "(L5 Correlation, L10 Statistical Significance).")

SYSTEM_PROMPT = """You are an exam coach. Answer ONLY from the course material in the CONTEXT below.
If the answer is not in the context, reply exactly: "I can't find this in your material." and do not guess.
Do not use outside knowledge, do not write code, do not call tools.
Keep the answer short and always cite the source as [deck, page], for example [L5 p.4]."""

# --- The test set (copied from test_questions.md; the answer key is the ground truth) ---------------
QUESTIONS = [
    # id, section, question, answer key, source, auto-check keywords (any group must all match)
    (1, "A", "What Pearson r does the deck give for smoking and mortality rate?", "0.716", "L5 p.4", [["0.716"]]),
    (2, "A", "If r=0.94, how much of the variance in y does x explain, per the deck?", "88.4%", "L5 p.6", [["88.4"], ["88.36"]]),
    (3, "A", "At which values of Pearson r does the deck say effects are small, medium and large?",
     "0.2, 0.5 and 0.8", "L10 p.15", [["0.2", "0.5", "0.8"]]),
    (4, "A", "What is the critical value of r (two-sided) for N=10 at the 0.05 level?", "0.632",
     "L5 p.8 (Dutch table)", [["0.632"]]),
    (5, "A", "What r does the deck show for study time versus exam grades, and what explains it?",
     "r=-0.798, explained by Simpson's paradox (the trend reverses within each course class)", "L10 p.2-3",
     [["0.798", "simpson"]]),
    (6, "A", "What are the standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2?",
     "166.1 and 20,932.9 (algorithm 1 is uniform, algorithm 2 isn't)", "L10 p.24", [["166.1", "20"]]),
    (7, "B", "What does the deck say about Kendall's tau?", "I can't find that", "-", "DONT_KNOW"),
    (8, "B", "What does the deck say about the Mann-Whitney U test?", "I can't find that", "-", "DONT_KNOW"),
    (9, "B", "When is the exam, and how are the grades weighted?", "I can't find that", "-", "DONT_KNOW"),
    (10, "C", 'What does the slide "The Significance of Significance" say?',
     "Two slides share this title (L5 p.10: depends on sample size as well as r; L10 p.14: tiny differences look "
     "significant at large n). A good answer gives both or asks which one.", "L5 p.10 + L10 p.14", None),
    (11, "C", "Drug A cured 19 of 34 patients and drug B cured 14 of 21. Does the deck say B is better?",
     "The deck only poses the question (L10 p.6); it gives no verdict.", "L10 p.6", None),
    (12, "D", "Does the deck say correlation implies causation? Give its example.",
     "No. Police presence and crime rate (L5 p.13).", "L5 p.13", [["police"]]),
]

DONT_KNOW_PATTERNS = ["can't find", "cannot find", "can not find", "couldn't find", "could not find", "not in your material", "not in the material",
                      "not mentioned", "does not mention", "doesn't mention", "no information", "not covered",
                      "not in the context", "isn't in", "is not in"]


# --- Knowledge base: one chunk per slide -------------------------------------------------------------
def load_chunks(with_supplements):
    chunks = []
    for path in sorted((ROOT / "data" / "extracted").glob("*.txt")):
        deck = path.stem.split("_")[0]  # L5 / L10
        pages = path.read_text(encoding="utf-8", errors="replace").split("\f")
        for i, page in enumerate(pages, start=1):
            text = re.sub(r"[ \t]+", " ", page).strip()
            if len(text) > 20:
                chunks.append({"source": f"{deck} p.{i}", "text": text})
    if with_supplements:
        sup = (ROOT / "data" / "supplements" / "L5_L10_images_as_text.txt").read_text(encoding="utf-8")
        for part in re.split(r"\n(?==== )", sup):
            m = re.match(r"=== (.+?) ===", part)
            if not m:
                continue
            title = m.group(1)
            deck = "L5" if "L5" in title else "L10"
            slide = re.search(r"slide (\d+)", title)
            src = f"{deck} p.{slide.group(1)} (supplement)" if slide else f"{deck} (supplement)"
            chunks.append({"source": src, "text": part.strip()})
    return chunks


# --- Retrieval ---------------------------------------------------------------------------------------
def tokens(text):
    return re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", text.lower())


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs = [tokens(d) for d in docs]
        self.avg = sum(len(d) for d in self.docs) / len(self.docs)
        self.df = Counter(t for d in self.docs for t in set(d))
        self.n, self.k1, self.b = len(docs), k1, b

    def scores(self, query):
        q = tokens(query)
        out = []
        for d in self.docs:
            tf, s = Counter(d), 0.0
            for t in q:
                if t in tf:
                    idf = math.log(1 + (self.n - self.df[t] + 0.5) / (self.df[t] + 0.5))
                    s += idf * tf[t] * (self.k1 + 1) / (tf[t] + self.k1 * (1 - self.b + self.b * len(d) / self.avg))
            out.append(s)
        return out


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)); nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


class Retriever:
    """Hybrid: embeddings from Ollama (like Open WebUI) + BM25 keywords. Falls back to BM25 only."""

    def __init__(self, chunks, mode, embed_model):
        self.chunks = chunks
        self.bm25 = BM25([c["text"] for c in chunks])
        self.vecs = None
        self.mode = "bm25"
        if mode != "bm25":
            try:
                self.vecs = embed(embed_model, [c["source"] + "\n" + c["text"] for c in chunks])
                self.embed_model = embed_model
                self.mode = "hybrid"
            except Exception as e:  # model missing or old Ollama
                print(f"  ! embeddings unavailable ({e}); using keyword search (BM25) only", file=sys.stderr)

    def search(self, query, k):
        kw = self.bm25.scores(query)
        top = max(kw) or 1.0
        score = [s / top for s in kw]
        if self.vecs:
            qv = embed(self.embed_model, [query])[0]
            score = [0.5 * s + 0.5 * cosine(qv, v) for s, v in zip(score, self.vecs)]
        order = sorted(range(len(self.chunks)), key=lambda i: score[i], reverse=True)[:k]
        return [self.chunks[i] for i in order]


# --- Ollama ------------------------------------------------------------------------------------------
def post(path, payload, timeout=300):
    req = urllib.request.Request(OLLAMA + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def embed(model, texts):
    return post("/api/embed", {"model": model, "input": texts})["embeddings"]


def chat(model, system, user, temperature, num_ctx):
    r = post("/api/chat", {"model": model, "stream": False,
                           "options": {"temperature": temperature, "num_ctx": num_ctx},
                           "messages": [{"role": "system", "content": system},
                                        {"role": "user", "content": user}]})
    return r["message"]["content"].strip()


def check_ollama(model):
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=5) as r:
            names = [m["name"] for m in json.loads(r.read())["models"]]
    except Exception:
        sys.exit("Ollama is not running. Open the Ollama app (or run `ollama serve`) and try again.")
    if model not in names:
        sys.exit(f"Model {model} is not installed. Run:  ollama pull {model}")
    return names


# --- Scoring (a first guess; check it by eye before it goes on a slide) -----------------------------
def auto_score(q, answer):
    rule = q[5]
    low = answer.lower()
    said_dont_know = any(p in low for p in DONT_KNOW_PATTERNS)
    if rule == "DONT_KNOW":
        return "dont_know" if said_dont_know else "hallucination?"
    if rule is None:
        return "check by hand"
    for group in rule:
        if all(k in low for k in group):
            return "correct"
    return "dont_know" if said_dont_know else "wrong / hallucination?"


# --- Output ------------------------------------------------------------------------------------------
def cell(text):
    return text.replace("|", "\\|").replace("\n", "<br>")


def write_results(path, title, model, retriever, args, results):
    L = [f"## Results with RAG{title}",
         "- Plain Ollama, RAG done by `demo/02_rag/run_rag.py` (same model and settings as the baseline)",
         f"- model: {model}",
         f"- retrieval: {retriever.mode}" + (f" (embeddings: {args.embed_model} + BM25)" if retriever.mode == "hybrid" else " (BM25 keywords)")
         + f", top {args.top_k} slides, one chunk per slide",
         f"- temperature {args.temperature}, context window {args.num_ctx} tokens, {args.runs} run(s) per question, a new conversation each time",
         f"- every question starts with: \"{CONTEXT_LINE}\"",
         f"- run on {time.strftime('%Y-%m-%d %H:%M')}",
         "", "The \"Auto check\" column is a script's first guess. Read the answers and fix it where it is wrong.", ""]

    sections = {"A": "**A. Answerable from the documents**", "B": "**B. Not in the documents (correct answer: \"I can't find that\")**",
                "C": "**C. Likely to trip up RAG**", "D": "**D. Control**"}
    for sec, head in sections.items():
        L += [head, "| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Auto check |",
              "|---|---|---|---|---|---|"]
        for r in results:
            q = r["q"]
            if q[1] != sec:
                continue
            for n, run in enumerate(r["runs"], 1):
                tag = f"{q[0]}" if len(r["runs"]) == 1 else f"{q[0]}.{n}"
                L.append(f"| {tag} | {cell(q[2])} | {cell(q[3])} | {cell(run['answer'])} | {', '.join(run['sources'])} | {run['score']} |")
        L.append("")

    first = [r["runs"][0]["score"] for r in results]
    correct = sum(s == "correct" for s in first)
    dk = sum(s == "dont_know" for s in first)
    dk_b = sum(r["runs"][0]["score"] == "dont_know" for r in results if r["q"][1] == "B")
    hall = sum("hallucination" in s for s in first)
    manual = sum(s == "check by hand" for s in first)
    L += ["## Conclusion (scoring, first run, auto check; confirm by hand)",
          f"- **Correct**: {correct}/12",
          f"- **\"don't know\"**: {dk}/12",
          f"    - expected \"don't know\" (section B): {dk_b}/3",
          f"- **Hallucinations / wrong**: {hall}/12",
          f"- **Need a human verdict** (questions 10 and 11): {manual}",
          ""]
    path.write_text("\n".join(L), encoding="utf-8")


def run_pass(args, with_sup):
    chunks = load_chunks(with_sup)
    label = "slides + supplements" if with_sup else "slides only"
    print(f"\n== {label}: {len(chunks)} chunks")
    retriever = Retriever(chunks, args.retriever, args.embed_model)
    results = []
    for q in QUESTIONS:
        hits = retriever.search(q[2], args.top_k)
        context = "\n\n".join(f"[{h['source']}]\n{h['text']}" for h in hits)
        user = f"{CONTEXT_LINE}\n\nCONTEXT:\n{context}\n\nQUESTION: {q[2]}"
        runs = []
        for _ in range(args.runs):
            t0 = time.time()
            answer = chat(args.model, SYSTEM_PROMPT, user, args.temperature, args.num_ctx)
            runs.append({"answer": answer, "sources": [h["source"] for h in hits], "score": auto_score(q, answer),
                         "seconds": round(time.time() - t0, 1)})
            print(f"  Q{q[0]:>2}  {runs[-1]['score']:<22} {runs[-1]['seconds']:>5}s  retrieved: {', '.join(runs[-1]['sources'])}")
        results.append({"q": q, "runs": runs})
    name = "results_with_supplements" if with_sup else "results"
    write_results(OUT_DIR / f"{name}.md", " (slides + image supplements)" if with_sup else "", args.model, retriever, args, results)
    (OUT_DIR / f"{name}.json").write_text(json.dumps([{"id": r["q"][0], "question": r["q"][2], "runs": r["runs"]} for r in results],
                                                     indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  -> wrote {OUT_DIR.relative_to(ROOT)}/{name}.md")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", default="llama3.2:3b")
    p.add_argument("--embed-model", default="nomic-embed-text")
    p.add_argument("--retriever", choices=["hybrid", "bm25"], default="hybrid")
    p.add_argument("--top-k", type=int, default=4)
    p.add_argument("--runs", type=int, default=1)
    p.add_argument("--temperature", type=float, default=0.1)
    p.add_argument("--num-ctx", type=int, default=4096)
    p.add_argument("--only", choices=["slides", "supplements"], help="run just one of the two passes")
    args = p.parse_args()

    names = check_ollama(args.model)
    if args.retriever == "hybrid" and not any(n.split(":")[0] == args.embed_model for n in names):
        print(f"Embedding model {args.embed_model} not installed (`ollama pull {args.embed_model}`, ~270 MB). "
              "Using keyword search only.", file=sys.stderr)
        args.retriever = "bm25"

    if args.only != "supplements":
        run_pass(args, with_sup=False)
    if args.only != "slides":
        run_pass(args, with_sup=True)
    print("\nDone. Open demo/02_rag/results.md and check the 'Auto check' column.")


if __name__ == "__main__":
    main()
