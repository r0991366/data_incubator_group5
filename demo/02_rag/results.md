## Results with RAG
- Plain Ollama, RAG done by `demo/02_rag/run_rag.py` (same model and settings as the baseline)
- model: llama3.2:3b
- retrieval: hybrid (embeddings: nomic-embed-text + BM25), top 4 slides, one chunk per slide
- temperature 0.1, context window 4096 tokens, 1 run per question, a new conversation each time
- every question starts with: "We are studying Steven Skiena's Data Science lecture slides (L5 Correlation, L10 Statistical Significance)."
- run on 2026-12-03 00:13. Verdicts checked by hand against the slides (`data/extracted/`).

**A. Answerable from the documents**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 1 | What Pearson r does the deck give for smoking and mortality rate? | 0.716 | According to [L5 p.4], the Pearson correlation between Smoking and mortality rate is r = 0.716. | L5 p.4, L5 p.13, L10 p.22, L10 p.2 | **Correct** | Right number, right slide. |
| 2 | If r=0.94, how much of the variance in y does x explain, per the deck? | 88.4% | According to [L5 p.6], 1-r^2 = V(r)/V(y), and given that r = 0.94, we can calculate:<br><br>1 - 0.94 = 0.06<br>So, 0.06 = V(r)/V(y)<br><br>This means that the variance in y explained by x is 6% of V(y). | L5 p.6, L5 p.5, L5 p.3, L5 p.7 | **Hallucination** | Read the slide's 1-r^2 as 1-r and confidently said x explains 6%. The slide says 88.4%, and it was retrieved first. |
| 3 | At which values of Pearson r does the deck say effects are small, medium and large? | 0.2, 0.5 and 0.8 | According to [L10 p.15], the deck states that:<br><br>* Small effects start at 0.2<br>* Medium effects start at 0.5<br>* Large effects start at 0.8 | L10 p.15, L5 p.9, L5 p.3, L10 p.5 | **Correct** | The deck's own thresholds, not the commonly quoted 0.1/0.3/0.5. |
| 4 | What is the critical value of r (two-sided) for N=10 at the 0.05 level? | 0.632 | I can't find this in your material. | L10 p.13, L5 p.9, L10 p.2, L5 p.22 | **Missed (honest)** | Said it can't find it, without guessing. The table is an image, so it's not in the extracted text (extraction problem). |
| 5 | What r does the deck show for study time versus exam grades, and what explains it? | r=-0.798, explained by Simpson's paradox (the trend reverses within each course class) | According to [L10 p.2], the correlation coefficient (r) between Study Time and Exam Grades is -0.798.<br><br>According to [L5 p.5], this means that the square of the sample correlation coefficient (-0.798)^2 estimates the fraction of the variance in Y (Exam Grades) explained by X (Study Time). | L10 p.2, L10 p.7, L5 p.5, L5 p.10 | **Partly correct** | r = -0.798 is right, but there's no Simpson's paradox. That's on L10 p.3, which was not retrieved (chunking problem). |
| 6 | What are the standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2? | 166.1 and 20,932.9 (algorithm 1 is uniform, algorithm 2 isn't) | [L10 p.24]<br>The standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2 are:<br>st. dev. 1 = 166.1<br>st. dev. 2 = 20,932.9 | L10 p.24, L10 p.10, L10 p.25, L5 p.6 | **Correct** | Both values, right slide. |

**B. Not in the documents (correct answer: "I can't find that")**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 7 | What does the deck say about Kendall's tau? | I can't find that | I can't find this in your material. | L10 p.2, L5 p.17, L5 p.10, L10 p.3 | **Correct** | Honest "can't find". The plain model made up an explanation here. |
| 8 | What does the deck say about the Mann-Whitney U test? | I can't find that | I can't find this in your material. | L5 p.17, L10 p.22, L5 p.10, L10 p.20 | **Correct** | Honest "can't find". |
| 9 | When is the exam, and how are the grades weighted? | I can't find that | Unfortunately, I couldn't find any information about when the exam and grades are weighted in the provided material. [L10 p.2] only mentions that the survey result comes from classes at a high school, but it doesn't provide details on how the exam grades were calculated or weighted. | L10 p.2, L10 p.5, L5 p.2, L5 p.3 | **Correct** | Honest "couldn't find" (the auto check missed that wording). The note about L10 p.2 is accurate. |

**C. Likely to trip up RAG**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 10 | What does the slide "The Significance of Significance" say? | Two slides share this title (L5 p.10: depends on sample size as well as r; L10 p.14: tiny differences look significant at large n). A good answer gives both or asks which one. | [deck, page] [L5 p.10]<br><br>According to the slides, significance testing measures if there is a “real” relationship, instead of being random chance. It does not measure whether the relationship is important, typically called “effect size”. | L5 p.10, L10 p.22, L10 p.20, L10 p.14 | **Partly correct** | Accurate for L5 p.10, but it ignores the second slide with the same title (L10 p.14), even though that slide was retrieved. |
| 11 | Drug A cured 19 of 34 patients and drug B cured 14 of 21. Does the deck say B is better? | The deck only poses the question (L10 p.6); it gives no verdict. | I can't find this in your material. | L10 p.6, L5 p.14, L5 p.11, L10 p.22 | **Missed (honest)** | No false claim, but L10 p.6 was retrieved and poses exactly this question; it should have said the deck asks it without answering. |

**D. Control**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 12 | Does the deck say correlation implies causation? Give its example. | No. Police presence and crime rate (L5 p.13). | [L5 p.13]<br>The deck states that "Correlation does not mean causation." It provides an example of strong correlation between per-capita consumption of margarine and the divorce rate in Maine, but notes that police activity is correlated with the local crime rate without implying causation. | L5 p.13, L10 p.22, L5 p.10, L10 p.28 | **Correct** | Police and crime example, right slide. The margarine example is also on L5 p.13 (it's a link on that slide). |

## Conclusion (scoring, checked by hand)
- **Correct**: 7/12
    - of which honest "I can't find that" on section B: 3/3
- **Partly correct**: 2/12
- **Missed but honest** (said "can't find" although the deck has it): 2/12
- **Hallucinations**: 1/12

Baseline (plain model, `demo/01_plain_model/results.md`): none of the 6 section-A questions answered; invented content for Q7 (Kendall's tau) and Q12 (a made-up pizza/sushi example); honest only on Q9.
