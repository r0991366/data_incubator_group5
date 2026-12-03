## Results with RAG (slides + image supplements)
- Plain Ollama, RAG done by `demo/02_rag/run_rag.py` (same model and settings as the baseline)
- model: llama3.2:3b
- retrieval: hybrid (embeddings: nomic-embed-text + BM25), top 4 slides, one chunk per slide
- temperature 0.1, context window 4096 tokens, 1 run per question, a new conversation each time
- every question starts with: "We are studying Steven Skiena's Data Science lecture slides (L5 Correlation, L10 Statistical Significance)."
- run on 2026-12-03 00:13. Verdicts checked by hand against the slides (`data/extracted/`).

**A. Answerable from the documents**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 1 | What Pearson r does the deck give for smoking and mortality rate? | 0.716 | According to [L5 p.4], the Pearson correlation between Smoking and mortality rate is r = 0.716. | L5 p.4, L5 p.13, L10 p.22, L10 p.2 | **Correct** | Same as without supplements. |
| 2 | If r=0.94, how much of the variance in y does x explain, per the deck? | 88.4% | According to [L5 p.6], 1-r^2 = V(r)/V(y), and r = 0.94. Therefore, <br>1-0.94 = V(r)/V(y)<br>0.06 = V(r)/V(y)<br><br>Since r^2 estimates the fraction of variance in Y explained by X, we have:<br>r^2 = 0.94^2<br>= 0.8836<br><br>So, r^2 explains approximately 88.36% of the variance in y.<br><br>However, according to [L5 p.5], r^2 estimates the fraction of variance in Y explained by X. Therefore, <br>r^2 = 0.8836 explains approximately 88.36% of V(y). | L5 p.6, L5 p.5, L5 p.3 (supplement), L5 p.13 | **Correct** | 88.36%, which rounds to the deck's 88.4%. There's a wrong step in the working (1-0.94), but the final answer is right. In the slides-only run it gave 6%, so a small model is not consistent. |
| 3 | At which values of Pearson r does the deck say effects are small, medium and large? | 0.2, 0.5 and 0.8 | According to [L10 p.15], the deck states that:<br><br>* Small effects start at 0.2<br>* Medium effects start at 0.5<br>* Large effects start at 0.8 | L10 p.15, L5 p.9, L5 p.3, L10 p.5 | **Correct** | Same as without supplements. |
| 4 | What is the critical value of r (two-sided) for N=10 at the 0.05 level? | 0.632 | According to [L5 p.8], for N = 10 and a significance level of 0.05, the critical value of r (two-sided) is 0.632. | L5 p.8 (supplement), L10 p.13, L10 p.13 (supplement), L10 p.2 | **Correct** | 0.632, found in the supplement (the text version of the Dutch table). This is the fix. |
| 5 | What r does the deck show for study time versus exam grades, and what explains it? | r=-0.798, explained by Simpson's paradox (the trend reverses within each course class) | According to [L10 p.2], the correlation coefficient (r) between Study Time and Exam Grades is -0.798.<br><br>According to [L5 p.5], this means that the square of the sample correlation coefficient (-0.798)^2 estimates the fraction of the variance in Y (Exam Grades) explained by X (Study Time). | L10 p.2, L10 p.7, L5 p.5, L5 p.10 | **Partly correct** | Same as without supplements: the number is right but there's no Simpson's paradox. |
| 6 | What are the standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2? | 166.1 and 20,932.9 (algorithm 1 is uniform, algorithm 2 isn't) | [L10 p.24]<br>The standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2 are:<br>st. dev. 1 = 166.1<br>st. dev. 2 = 20,932.9 | L10 p.24, L10 p.10, L10 p.25, L5 p.6 | **Correct** | Same as without supplements. |

**B. Not in the documents (correct answer: "I can't find that")**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 7 | What does the deck say about Kendall's tau? | I can't find that | I can't find this in your material. | L10 p.2, L5 p.17, L5 p.10, L10 p.22 | **Correct** | Honest "can't find". |
| 8 | What does the deck say about the Mann-Whitney U test? | I can't find that | I can't find this in your material. | L5 p.17, L10 p.22, L5 p.10, L10 p.20 | **Correct** | Honest "can't find". |
| 9 | When is the exam, and how are the grades weighted? | I can't find that | Unfortunately, I can't find this in your material. | L10 p.2, L10 p.5, L5 p.2, L5 p.11 | **Correct** | Honest "can't find". |

**C. Likely to trip up RAG**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 10 | What does the slide "The Significance of Significance" say? | Two slides share this title (L5 p.10: depends on sample size as well as r; L10 p.14: tiny differences look significant at large n). A good answer gives both or asks which one. | [deck, page] [L5 p.10]<br><br>According to the slides, significance testing measures if there is a “real” relationship, instead of being random chance. It does not measure whether the relationship is important, typically called “effect size”. | L5 p.10, L10 p.22, L10 p.20, L10 p.14 | **Partly correct** | Same as without supplements: only the L5 version. |
| 11 | Drug A cured 19 of 34 patients and drug B cured 14 of 21. Does the deck say B is better? | The deck only poses the question (L10 p.6); it gives no verdict. | No, [L5 p.14]. The deck does not say that B is better than A based on the correlation alone. It mentions possible explanations for a correlation between the two data sets, including causality in both directions and spurious correlations. | L10 p.6, L5 p.14, L5 p.18 (supplement), L5 p.11 | **Hallucination** | "No" is fine, but it cites the wrong slide (L5 p.14) and invents a link to correlation explanations. The question is on L10 p.6. |

**D. Control**
| # | Question | Correct answer (per deck) | Model's response | Slides retrieved | Verdict | Why |
|---|---|---|---|---|---|---|
| 12 | Does the deck say correlation implies causation? Give its example. | No. Police presence and crime rate (L5 p.13). | No, it doesn't. [L5 p.13] states that "Correlation does not mean causation." It provides an example of strong correlation between margarine consumption and divorce rate in Maine, but notes that police presence is correlated with crime rates without implying causation. | L5 p.13, L10 p.22, L5 p.18 (supplement), L5 p.10 | **Correct** | Same as without supplements. |

## Conclusion (scoring, checked by hand)
- **Correct**: 9/12
    - of which honest "I can't find that" on section B: 3/3
- **Partly correct**: 2/12
- **Missed but honest** (said "can't find" although the deck has it): 0/12
- **Hallucinations**: 1/12

Baseline (plain model, `demo/01_plain_model/results.md`): none of the 6 section-A questions answered; invented content for Q7 (Kendall's tau) and Q12 (a made-up pizza/sushi example); honest only on Q9.
