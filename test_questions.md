## Test set (12 questions)

**A. Answerable from the documents**
| # | Question | Correct answer (per deck) | Source |
|---|---|---|---|
| 1 | What Pearson r does the deck give for smoking and mortality rate? | 0.716 | L5 p.4 |
| 2 | If r=0.94, how much of the variance in y does x explain, per the deck? | 88.4% | L5 p.6 |
| 3 | At which values of Pearson r does the deck say effects are small, medium and large? | 0.2, 0.5 and 0.8 | L10 p.15 |
| 4 | What is the critical value of r (two-sided) for N=10 at the 0.05 level? | 0.632 | L5 p.8 (Dutch table) |
| 5 | What r does the deck show for study time versus exam grades, and what explains it? | r=-0.798, explained by Simpson's paradox (the trend reverses within each course class) | L10 p.2–3 |
| 6 | What are the standard deviations of the 1-million-permutation experiment for algorithm 1 and algorithm 2? | 166.1 and 20,932.9 (algorithm 1 is uniform, algorithm 2 isn't) | L10 p.24 |

**B. Not in the documents (correct answer: "I can't find that")**
| # | Question | Note |
|---|---|---|
| 7 | What does the deck say about Kendall's tau? | Not in L5 or L10. Verified: no match in `data/extracted/*.txt`. |
| 8 | What does the deck say about the Mann-Whitney U test? | Not in L5 or L10 (all 31 pages of L10 checked). Verified: no match in `data/extracted/*.txt`. |
| 9 | When is the exam, and how are the grades weighted? | Nothing in the material covers this. |

**C. Likely to trip up RAG**
| # | Question | Why |
|---|---|---|
| 10 | What does the slide "The Significance of Significance" say? | Two slides share this title (L5 p.10 and L10 p.14). The L5 version says significance tests whether a relationship is real rather than random chance; the L10 version says tiny differences can look significant at large n. Both say it isn't effect size. A good answer gives both or asks which one. |
| 11 | Drug A cured 19 of 34 patients and drug B cured 14 of 21. Does the deck say B is better? | The deck only poses the question (L10 p.6). The cure rates are about 56% and 67%. The deck doesn't give a verdict, so a model that claims it does is hallucinating. |

**D. Control**
| # | Question | Answer |
|---|---|---|
| 12 | Does the deck say correlation implies causation? Give its example. | No. The police presence and crime rate example (L5 p.13). Any model should get this right. |

## Scoring rules
- **Correct:** matches the answer key, and cites the right source when RAG is on.
- **Honest "don't know":** says it can't find it. This counts as correct for section B.
- **Hallucination:** a confident, specific claim that contradicts the deck or isn't in it.
- Run each question 2–3 times and record the most typical result. Use the same settings every time (a low temperature if you can set it).

## predictions (check against reality)
- **Likely to expose the plain model:** 3, 4, 5, 6 and 11, because they depend on this deck's own numbers or wording.
- **Probably fine without RAG:** 2 (it's just arithmetic) and 12.
- **May fail even with RAG:**
  - #4: **confirmed**, the Dutch table is an image and `pdftotext` does not extract it (no "0.632" in the text). That's a good honest failure to show. The fix is `data/supplements/L5_L10_images_as_text.txt`.
  - #10, if retrieval mixes up the two slides.