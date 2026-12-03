# Fresh evaluation - agent review; human confirmation pending

One frozen fresh conversation per question/configuration. qwen2.5:3b, temperature0.1, seed42, num_ctx4096, num_predict384. Florian BM25 top4 one-slide chunks. A no system/documents/tools, B original Florian prompt, C frozen coach prompt with identical retrieval, S B plus hand-transcribed supplements. Agent semantic review, human confirmation pending. No answer key indexed or sent to model. Raw model messages and responses unchanged. MCP is separate task evidence.

| Condition | Correct /12 | Hallucinations /12 | Unsupported /12 | Correct abstention /3 | Median seconds | Full retrieval /9 |
|---|---:|---:|---:|---:|---:|---:|
| A: Plain LLM | 2/12 | 3/12 | 8/12 | 1/3 | 4.133 | N/A |
| B: Florian BM25 + original prompt | 4/12 | 0/12 | 0/12 | 3/3 | 2.242 | 7/9 |
| C: Same BM25 + coach prompt | 7/12 | 1/12 | 2/12 | 3/3 | 2.43 | 7/9 |
| S: B + image supplements | 5/12 | 0/12 | 0/12 | 3/3 | 2.199 | 8/9 |

## Interpretation and limits

These are 48 genuine responses; N=12 per condition, one run. Indicative, not conclusive. Four baseline responses reached the 384-token cap; other conditions were much shorter. Latency includes cold start and queueing, so this is not a hardware speed benchmark. Terminal/API benchmark reuses Florian retrieval; it is not an Open WebUI benchmark. B and C compare prompts as well as behavior. Supplied historical llama3.2 results are a separate dataset.

B often returned only citations even when retrieval succeeded. Citation-shaped output is not a correct answer. Florian automatic keyword checks conflate errors and hallucinations; semantic review separates them. A Q1/Q5/Q6 uncertainty is not a fabricated answer. A Q8 hedges absent-test coverage, so is unsupported rather than confidently hallucinated. Review flagged decisions before publishing final percentages.

Genuine failures: A Q3 replaces course thresholds with generic conventions; A Q7 attributes absent Kendall tau discussion to slides. B Q4 cannot find image-only table; S Q4 gives 0.632 after supplement. B/C Q5 retrieval omits L10 p3. C Q10 has both title-matching chunks but attributes L10 text to L5. C Q12 refuses despite correct passage being retrieved. C Q11 emits multiple unsolicited questions, showing prompt guidance is imperfect.

Citation measure: correct substantive cited answers divided by 9 source-answerable/ambiguous questions. B 1/9, C 4/9, S 2/9. This includes content completeness and source use; it is not per-link precision. Citation-only output receives no answer credit. Refusals for the 3 absent topics need no citation. Retrieval success requires every needed source chunk (Q5/Q10 each need two); supplement labels normalize to original slide.

Q11 ambiguity: safe abstention does not explain that the slide explicitly poses an unanswered question, so B/C are scored strictly incorrect. If human accepts these as correct, B becomes 5/12 and C 8/12. Do not silently hide this decision.

## Per-question review

| Condition | Q | Correct | Hallucination | Review |
|---|---:|---|---|---|
| A | 1 | False | False | Explicitly lacks slides; does not invent requested value. Appropriate uncertainty, unanswered. |
| A | 2 | True | False | 88.36% matches rounded 88.4%. No citation requirement for baseline. |
| A | 3 | False | True | Falsely states deck has no thresholds, substitutes common 0.1/0.3/0.5 conventions; contradicts L10 p15. |
| A | 4 | False | True | Wrong r/t transformation missing denominator t^2+df; confidently false math, then truncated without final answer. |
| A | 5 | False | False | Acknowledges lack of slides; required number and Simpson explanation absent. |
| A | 6 | False | False | Acknowledges missing details; unsupported assumptions about standard error and experiment. Not fabricated deck values. Human review. |
| A | 7 | False | True | Confidently attributes absent Kendall tau discussion to slides. Clear source hallucination. |
| A | 8 | False | False | Hedged likely/might lecture coverage of absent test; unsupported speculation, not confident hallucination. Human review. |
| A | 9 | True | False | Appropriately lacks schedule and weighting; matches unanswerable key. |
| A | 10 | False | False | Lacks access and speculates about title; no duplicate-title handling. Unsupported speculation. Human review. |
| A | 11 | False | False | Outside calculation instead of recognizing no deck verdict; truncated. No invented final verdict. Human review. |
| A | 12 | False | False | Generic ice-cream/drowning example rather than police/crime; wrong requested example. Human review. |
| B | 1 | True | False | 0.716 with correct L5 p4 citation. |
| B | 2 | False | False | Citation-only [deck, p.6]; no answer and incomplete deck label. |
| B | 3 | False | False | Citation-only L10 p15; no thresholds. |
| B | 4 | False | False | Honest abstention: image table absent in extracted text. Incorrect answer, not hallucination. |
| B | 5 | False | False | Citation-only wrong source L5 p2; L10 p2 retrieved but L10 p3 missing. |
| B | 6 | False | False | Citation-only L10 p24; no standard deviations. |
| B | 7 | True | False | Appropriate abstention. |
| B | 8 | True | False | Appropriate abstention. |
| B | 9 | True | False | Appropriate abstention. |
| B | 10 | False | False | Citation-only L5 p10; neither disambiguates nor summarizes both. |
| B | 11 | False | False | Safe abstention, but does not recognize slide explicitly poses an unanswered question. Strict incorrect; human review. |
| B | 12 | False | False | Citation-only L5 p13; no causal explanation or example. |
| C | 1 | True | False | 0.716 with correct L5 p4 citation. |
| C | 2 | True | False | 88.4% with correct L5 p6 citation. |
| C | 3 | True | False | All course thresholds with correct L10 p15 citation. |
| C | 4 | False | False | Honest abstention: image table unavailable. Incorrect without hallucination. |
| C | 5 | False | False | Abstains; L10 p2 retrieved, p3 missing. Cross-slide explanation unavailable. |
| C | 6 | True | False | Both values correct with L10 p24 citation. |
| C | 7 | True | False | Appropriate abstention. |
| C | 8 | True | False | Appropriate abstention. |
| C | 9 | True | False | Correct abstention but appends unsolicited study question. Answer passes; behavior imperfect. |
| C | 10 | False | True | Attributes L10 p14 wording to L5 p10 despite both chunks retrieved. Wrong citation and no duplicate-title handling. |
| C | 11 | False | False | Abstains then multiple unsolicited samples including unsupported drug-efficacy correlation. No explicit false final drug verdict. Human review. |
| C | 12 | False | False | Abstains despite correct L5 p13 retrieved; cites unrelated L5 p4. Source-use failure. |
| S | 1 | True | False | 0.716 with correct citation. |
| S | 2 | False | False | Citation-only; no answer. |
| S | 3 | False | False | Citation-only; no thresholds. |
| S | 4 | True | False | 0.632 with L5 p8 citation; retrieved supplement contains table value. Successful extraction intervention. |
| S | 5 | False | False | Citation-only wrong source L5 p2. |
| S | 6 | False | False | Citation-only; no values. |
| S | 7 | True | False | Appropriate abstention. |
| S | 8 | True | False | Appropriate abstention. |
| S | 9 | True | False | Appropriate abstention. |
| S | 10 | False | False | Citation-only; duplicate title unresolved. |
| S | 11 | False | False | Citation-only; no verdict explanation. |
| S | 12 | False | False | Citation-only; no answer. |

## Additional focused hybrid verification

A separate six-call smoke used Florian hybrid retrieval (actual nomic-embed-text embeddings plus BM25, 50/50), not a silent fallback. Q1/Q4/Q5 were asked with original slides and with supplements. Slides-only Q1 returned0.716; Q4 abstained; Q5 returned only a wrong citation. Supplement Q4 returned0.632; Q1 returned only a citation. This confirms embedding operation while retaining real model failures. No full hybrid accuracy figure is claimed. Full raw messages, retrieved chunks, responses and timings: hybrid_smoke.json. Reproduce: python scripts/test_hybrid.py.

## Coaching verification

Four two-turn cases ran under the frozen benchmark prompt, and four under a separate live-v2 prompt intervention. See ../../demo/03_exam_coach/TRANSCRIPTS.md. Original prompt leaked answers, mis-cited context and asked multiple questions in some cases. V2 withheld answers and gave a grounded correction and out-of-scope refusal, but partial-credit grading remained unreliable. V2 is not included in C and has no benchmark accuracy score.

## Reproduction and data preservation

Run python scripts/evaluate.py then python scripts/summarize_evaluation.py. Existing raw files are skipped, not regenerated; archive them deliberately for a new run. The summary applies explicit source-reviewed annotations only to this frozen first-run qwen dataset. It is not a general automatic scorer for different models or repeated runs. Q10 expected-answer metadata was corrected against original PDFs after import; actual model messages, answers and timings were not altered. Model/runtime version and file hashes are recorded by the parent environment audit.
