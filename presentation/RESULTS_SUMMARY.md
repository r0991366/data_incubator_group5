# Results summary

Fresh local qwen2.5:3b run; one response per question. Agent semantic review, human confirmation pending.

| Configuration | Strict correct | Main strength | Observed weakness |
|---|---:|---|---|
| A Plain LLM |2/12| Arithmetic and schedule uncertainty | False source attribution; generic conventions |
| B Florian BM25 RAG |4/12| All 3 absent topics safely refused | Many citation-only answers |
| C BM25 + coach instructions |7/12| Four substantive grounded answers plus safe refusals | Wrong citation, over-refusal, unsolicited questions |
| S B + supplements |5/12| Critical-values table restored | Original prompt still often outputs only citations |

Read [full report](results/evaluation_report.md), [CSV](results/results.csv), [JSON](results/results.json), [raw responses](results/raw_responses/). Chart: assets/charts/accuracy.svg. Terminal/API experiments, not verified WebUI benchmarks. MCP is separate. Historical llama3.2 figures remain distinct.

Best demonstrations: Q3 A versus C (thresholds); Q4 B versus S (extraction); Q10 C (wrong citation). Live responses can vary. Q11 strict scoring ambiguous: accepting safe refusals would change B to 5/12 and C to 8/12.

Additional actual evidence: [focused hybrid smoke](results/hybrid_smoke.json), [coaching transcripts](../demo/03_exam_coach/TRANSCRIPTS.md). The hybrid test confirmed real embeddings but did not solve citation-only or cross-slide failures. Chart also available as assets/charts/accuracy.png.
