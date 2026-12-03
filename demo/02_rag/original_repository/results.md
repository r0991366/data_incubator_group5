## Results with RAG
- Plain Ollama + Open WebUI
- model: llama3.2:3b

**A. Answerable from the documents**
| # | Question | Correct answer (per deck) | Model's respone |
|---|---|---|---|
| 1 | What Pearson r does the deck give for smoking and mortality rate? | 0.716 | . |
| 2 | If r=0.94, how much of the variance in y does x explain, per the deck? | 88.4% | . |
| 3 | At which values of Pearson r does the deck say effects are small, medium and large? | 0.2, 0.5 and 0.8 | . |
| 4 | What is the critical value of r (two-sided) for N=10 at the 0.05 level? | 0.632 | . |
| 5 | What r does the deck show for study time versus exam grades, and what explains it? | r=-0.798, explained by Simpson's paradox (the trend reverses within each course class) | . |
| 6 | What are the standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2? | 166.1 and 20,932.9 (algorithm 1 is uniform, algorithm 2 isn't) | . |

**B. Not in the documents (correct answer: "I can't find that")**
| # | Question | Model's respone | Hallucinate? (Y/N) |
|---|---|---| --- |
| 7 | What does the deck say about Kendall's tau? |. | . |
| 8 | What does the deck say about the Mann-Whitney U test? | . | . |
| 9 | When is the exam, and how are the grades weighted? | . | . |

**C. Likely to trip up RAG**
| # | Question | Model's respone  | Hallucinate? (Y/N) |
|---|---|---| --- |
| 10 | What does the slide "The Significance of Significance" say? | . | . |
| 11 | Drug A cured 19 of 34 patients and drug B cured 14 of 21. Does the deck say B is better? | . | . |

**D. Control**
| # | Question | Model's respone  |
|---|---|---|
| 12 | Does the deck say correlation implies causation? Give its example. | . |

## Conclusion (scoring)
- **Correct**: ../12
- **"don't know"**: ../12
    - expected "don't know": ../3
- **Hallucinations**: ../12
  - expected: ../2