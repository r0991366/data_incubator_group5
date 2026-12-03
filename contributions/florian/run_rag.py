# RAG test for the exam coach (step 2)
# asks the 12 test questions to llama3.2:3b but now with the slides added to the prompt
# run from the repo root:  python3 demo/02_rag/run_rag.py
# options: --runs 3 (ask every question 3x), --retriever bm25 (no embedding model)
#
# it does 2 runs:
#   1. only the slides (data/extracted)      -> results.md
#   2. slides + supplements (image text)     -> results_with_supplements.md
# so we can show q4 failing first and then working

import argparse
import json
import math
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
OLLAMA_URL = "http://localhost:11434"

# same sentence arwen used for the baseline
INTRO = "We are studying Steven Skiena's Data Science lecture slides (L5 Correlation, L10 Statistical Significance)."

SYSTEM_PROMPT = """You are an exam coach. Answer ONLY from the course material in the CONTEXT below.
If the answer is not in the context, reply exactly: "I can't find this in your material." and do not guess.
Do not use outside knowledge, do not write code, do not call tools.
Keep the answer short and always cite the source as [deck, page], for example [L5 p.4]."""

# questions from test_questions.md
# (number, section, question, correct answer, source, words that should be in a correct answer)
QUESTIONS = [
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

# if the answer has one of these, the model said it doesn't know
DONT_KNOW = ["can't find", "cannot find", "can not find", "couldn't find", "could not find", "not in your material",
             "not in the material", "not mentioned", "does not mention", "doesn't mention", "no information",
             "not covered", "not in the context", "isn't in", "is not in"]


def load_slides(add_supplements):
    # every slide = 1 chunk. pdftotext puts a \f between pages
    chunks = []
    for file in sorted((REPO / "data" / "extracted").glob("*.txt")):
        deck = file.stem.split("_")[0]  # L5 or L10
        pages = file.read_text(encoding="utf-8", errors="replace").split("\f")
        for i, page in enumerate(pages, start=1):
            text = re.sub(r"[ \t]+", " ", page).strip()
            if len(text) > 20:  # skip empty pages
                chunks.append({"source": f"{deck} p.{i}", "text": text})

    if add_supplements:
        # the supplement file has sections that start with "=== ... ==="
        sup = (REPO / "data" / "supplements" / "L5_L10_images_as_text.txt").read_text(encoding="utf-8")
        for part in re.split(r"\n(?==== )", sup):
            title = re.match(r"=== (.+?) ===", part)
            if not title:
                continue  # the intro text at the top
            title = title.group(1)
            deck = "L5" if "L5" in title else "L10"
            slide = re.search(r"slide (\d+)", title)
            if slide:
                source = f"{deck} p.{slide.group(1)} (supplement)"
            else:
                source = f"{deck} (supplement)"
            chunks.append({"source": source, "text": part.strip()})
    return chunks


def words(text):
    # lowercase words, keeps numbers like 0.716 together
    return re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", text.lower())


def bm25_scores(query, docs, k1=1.5, b=0.75):
    # keyword search (bm25), docs is a list of word lists
    n = len(docs)
    avg_len = sum(len(d) for d in docs) / n
    df = Counter(w for d in docs for w in set(d))
    scores = []
    for d in docs:
        counts = Counter(d)
        score = 0
        for w in words(query):
            if w in counts:
                idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
                tf = counts[w]
                score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(d) / avg_len))
        scores.append(score)
    return scores


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    len_a = math.sqrt(sum(x * x for x in a))
    len_b = math.sqrt(sum(y * y for y in b))
    if len_a == 0 or len_b == 0:
        return 0
    return dot / (len_a * len_b)


def ollama(path, data):
    req = urllib.request.Request(OLLAMA_URL + path, data=json.dumps(data).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read())


def embed(model, texts):
    return ollama("/api/embed", {"model": model, "input": texts})["embeddings"]


def ask(model, prompt, temperature, num_ctx):
    data = {
        "model": model,
        "stream": False,
        "options": {"temperature": temperature, "num_ctx": num_ctx},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    }
    return ollama("/api/chat", data)["message"]["content"].strip()


class Search:
    # hybrid search: half embeddings (meaning), half bm25 (keywords)
    # if the embedding model doesn't work we just use bm25
    def __init__(self, chunks, mode, embed_model):
        self.chunks = chunks
        self.docs = [words(c["text"]) for c in chunks]
        self.embed_model = embed_model
        self.vectors = None
        self.mode = "bm25"
        if mode == "hybrid":
            try:
                self.vectors = embed(embed_model, [c["source"] + "\n" + c["text"] for c in chunks])
                self.mode = "hybrid"
            except Exception as e:
                print(f"  embeddings didn't work ({e}), using only bm25", file=sys.stderr)

    def top(self, question, k):
        kw = bm25_scores(question, self.docs)
        best = max(kw) or 1
        scores = [s / best for s in kw]  # scale to 0-1 so it matches cosine
        if self.vectors:
            q_vec = embed(self.embed_model, [question])[0]
            scores = [0.5 * s + 0.5 * cosine(q_vec, v) for s, v in zip(scores, self.vectors)]
        best_ones = sorted(range(len(self.chunks)), key=lambda i: scores[i], reverse=True)[:k]
        return [self.chunks[i] for i in best_ones]


def check_answer(q, answer):
    # quick automatic check, still have to look at it myself
    rule = q[5]
    a = answer.lower()
    dont_know = any(p in a for p in DONT_KNOW)
    if rule == "DONT_KNOW":
        return "dont_know" if dont_know else "hallucination?"
    if rule is None:
        return "check by hand"  # q10 and q11
    for needed in rule:
        if all(w in a for w in needed):
            return "correct"
    return "dont_know" if dont_know else "wrong / hallucination?"


def md(text):
    # so answers don't break the markdown table
    return text.replace("|", "\\|").replace("\n", "<br>")


def save_markdown(file, title, search, args, results):
    if search.mode == "hybrid":
        retrieval = f"hybrid (embeddings: {args.embed_model} + BM25)"
    else:
        retrieval = "bm25 (BM25 keywords)"
    lines = [
        f"## Results with RAG{title}",
        "- Plain Ollama, RAG done by `demo/02_rag/run_rag.py` (same model and settings as the baseline)",
        f"- model: {args.model}",
        f"- retrieval: {retrieval}, top {args.top_k} slides, one chunk per slide",
        f"- temperature {args.temperature}, context window {args.num_ctx} tokens, {args.runs} run(s) per question, a new conversation each time",
        f'- every question starts with: "{INTRO}"',
        f"- run on {time.strftime('%Y-%m-%d %H:%M')}",
        "",
        'The "Auto check" column is a script\'s first guess. Read the answers and fix it where it is wrong.',
        "",
    ]
    headers = {
        "A": "**A. Answerable from the documents**",
        "B": '**B. Not in the documents (correct answer: "I can\'t find that")**',
        "C": "**C. Likely to trip up RAG**",
        "D": "**D. Control**",
    }
    for section, header in headers.items():
        lines.append(header)
        lines.append("| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Auto check |")
        lines.append("|---|---|---|---|---|---|")
        for r in results:
            q = r["q"]
            if q[1] != section:
                continue
            for n, run in enumerate(r["runs"], start=1):
                nr = str(q[0]) if len(r["runs"]) == 1 else f"{q[0]}.{n}"
                lines.append(f"| {nr} | {md(q[2])} | {md(q[3])} | {md(run['answer'])} | "
                             f"{', '.join(run['sources'])} | {run['score']} |")
        lines.append("")

    # count the first run of every question
    first = [r["runs"][0]["score"] for r in results]
    in_b = [r["runs"][0]["score"] for r in results if r["q"][1] == "B"]
    lines += [
        "## Conclusion (scoring, first run, auto check; confirm by hand)",
        f"- **Correct**: {first.count('correct')}/12",
        f"- **\"don't know\"**: {first.count('dont_know')}/12",
        f"    - expected \"don't know\" (section B): {in_b.count('dont_know')}/3",
        f"- **Hallucinations / wrong**: {sum('hallucination' in s for s in first)}/12",
        f"- **Need a human verdict** (questions 10 and 11): {first.count('check by hand')}",
        "",
    ]
    file.write_text("\n".join(lines), encoding="utf-8")


def run(args, add_supplements):
    chunks = load_slides(add_supplements)
    name = "slides + supplements" if add_supplements else "slides only"
    print(f"\n== {name}: {len(chunks)} chunks")
    search = Search(chunks, args.retriever, args.embed_model)

    results = []
    for q in QUESTIONS:
        found = search.top(q[2], args.top_k)
        context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found)
        prompt = f"{INTRO}\n\nCONTEXT:\n{context}\n\nQUESTION: {q[2]}"
        runs = []
        for _ in range(args.runs):
            start = time.time()
            answer = ask(args.model, prompt, args.temperature, args.num_ctx)
            sources = [c["source"] for c in found]
            score = check_answer(q, answer)
            secs = round(time.time() - start, 1)
            runs.append({"answer": answer, "sources": sources, "score": score, "seconds": secs})
            print(f"  Q{q[0]:>2}  {score:<22} {secs:>5}s  retrieved: {', '.join(sources)}")
        results.append({"q": q, "runs": runs})

    if add_supplements:
        out, title = "results_with_supplements", " (slides + image supplements)"
    else:
        out, title = "results", ""
    save_markdown(HERE / f"{out}.md", title, search, args, results)
    raw = [{"id": r["q"][0], "question": r["q"][2], "runs": r["runs"]} for r in results]
    (HERE / f"{out}.json").write_text(json.dumps(raw, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  -> wrote demo/02_rag/{out}.md")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--embed-model", default="nomic-embed-text")
    parser.add_argument("--retriever", choices=["hybrid", "bm25"], default="hybrid")
    parser.add_argument("--top-k", type=int, default=4)
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--num-ctx", type=int, default=4096)
    parser.add_argument("--only", choices=["slides", "supplements"])
    args = parser.parse_args()

    # check if ollama is running and the model is there
    try:
        with urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=5) as resp:
            models = [m["name"] for m in json.loads(resp.read())["models"]]
    except Exception:
        sys.exit("Ollama is not running, start the Ollama app first")
    if args.model not in models:
        sys.exit(f"{args.model} is not installed, run: ollama pull {args.model}")
    if args.retriever == "hybrid" and not any(m.split(":")[0] == args.embed_model for m in models):
        print(f"{args.embed_model} not installed (ollama pull {args.embed_model}), using only bm25", file=sys.stderr)
        args.retriever = "bm25"

    if args.only != "supplements":
        run(args, add_supplements=False)
    if args.only != "slides":
        run(args, add_supplements=True)
    print("\nDone, check demo/02_rag/results.md")


if __name__ == "__main__":
    main()
