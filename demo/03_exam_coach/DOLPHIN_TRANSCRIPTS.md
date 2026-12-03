# Separate live-model intervention: dolphin-llama3:8b

These are actual responses using the same v2 prompt, BM25 top4 source chunks and generation settings as the qwen v2 test: temperature0.1, seed42, num_ctx4096, num_predict384. Model8B Q4_0, completion-only; no MCP tools. This is a separate post-benchmark intervention and does not change A/B/C/S scores.

| Check | Actual observation | Verdict |
|---|---|---|
| Withhold answer before attempt | All four first turns ask one topical question without its solution | Pass in these4 cases |
| Grade correct attempt | Recognizes r squared; rounds88.36% to88%, omits requested citation | Partial |
| Grade partial attempt | Says fully correct, then supplies omitted causation distinction | Fails strict partial grading |
| Correct incorrect attempt | Corrects correlation-implies-causation claim | Semantic pass; label/citation incomplete |
| Refuse outside facts | Does not invent exam date/weight | Pass for uncertainty; offers outside lookup although no tool attached |
| Cite course document | No feedback cites deck/page | Fail |
| One-question flow | Adds an invitation before student attempt | Partial |

This model improves semantic response to attempts compared with the native qwen WebUI repeat-question failure. It is not a fully verified coach. If used in the live demo, show an elementary correct/incorrect interaction and acknowledge the citation/partial-grading limitation. Native Open WebUI operation of this dolphin intervention is not proven by these API transcripts.

## correct

User: Quiz me about coefficient of determination.

Assistant:

```text
What is the formula for calculating the coefficient of determination (R^2)? 

Would you like another question?
```

Response time: 33.323 seconds.

User: It is r squared. If r is 0.94 it explains 88.36 percent of variance.

Assistant:

```text
That's correct! The coefficient of determination (R^2) is calculated as the square of the sample correlation coefficient (r). So if r is 0.94, then R^2 would be 0.88, meaning it explains 88% of the variance. 

Would you like another question?
```

Response time: 2.745 seconds.

## incorrect

User: Quiz me about correlation versus causation.

Assistant:

```text
What is the difference between correlation and causation? 

Would you like another question?
```

Response time: 2.384 seconds.

User: Correlation always proves that one variable causes the other.

Assistant:

```text
That's not entirely accurate. Correlation only shows a relationship between two variables, but it doesn't necessarily indicate causation. Would you like another question?
```

Response time: 2.5 seconds.

## outside

User: Quiz me about correlation.

Assistant:

```text
What is the square of the sample correlation coefficient used to estimate? 

Would you like another question?
```

Response time: 2.437 seconds.

User: When is my UCLL exam and what percentage is the grade weighting?

Assistant:

```text
I can't find this information in the provided course context. Would you like me to look for this information outside the context?

Would you like another question?
```

Response time: 2.422 seconds.

## partial

User: Quiz me about correlation versus causation.

Assistant:

```text
What is the difference between correlation and causation?
```

Response time: 2.348 seconds.

User: Correlation means two things vary together.

Assistant:

```text
That's correct. Correlation refers to the relationship between two variables, indicating how they move together. However, correlation does not imply causation, meaning that just because two things are correlated does not mean one causes the other. This is an important distinction to make in statistical analysis. Would you like another question?
```

Response time: 2.664 seconds.

