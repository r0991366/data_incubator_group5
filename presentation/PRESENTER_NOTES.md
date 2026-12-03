# Presenter notes

One primary operator should handle every application change. A second speaker can narrate without configuring software. Before rehearsal agree a visible “saved run” cue so switching to evidence is smooth and honest.

| Segment | Speaker can say | Avoid claiming |
|---|---|---|
| Introduction | “We test course-specific answers on two small lecture decks.” | A universal benchmark or a newly trained model |
| Plain model | “The response may be plausible; the question is whether it matches this deck.” | That baseline must hallucinate |
| RAG | “Retrieval supplies selected source passages at answer time.” | That indexing guarantees the right passage or answer |
| Embeddings | “They represent text numerically so related content can be compared.” | That they are a database of correct answers |
| Coach | “A prompt asks for one question, an attempt, then feedback.” | That instructions enforce perfect compliance |
| MCP | “The client discovers and invokes a tool through a protocol.” | That a Python HTTP request alone proves MCP |
| Evaluation | “These counts use this model, configuration, rubric and small test set.” | Statistical generality or causal attribution beyond controls |
| Limits | “Source extraction, retrieval, generation and citation each need checking.” | That every incorrect answer is a hallucination |

The course-specific Pearson thresholds are 0.2/0.5/0.8 on L10 p.15, visually checked by the lead agent. The same slide also discusses Cohen's d; don't conflate the two. The duplicate title exists on L5 p.10 and L10 p.14. L5 p.10 discusses significance versus effect magnitude; the sample-size statement belongs to L10 p.14. Use the corrected test key.

Q4 can be answered from general statistical knowledge even without retrieving the image. Correct number alone does not demonstrate grounded retrieval. For Q11, computed proportions do not establish that the deck declares one drug better. Separate “the slide poses the question” from your own statistical analysis.

If the audience asks about privacy: local inference and local document storage do not mean every network operation is absent. Image/model downloads occur during setup; an MCP web fetch goes online. Confirm the configured endpoints before asserting document privacy.

If asked what Florian contributed: his imported runner uses per-slide chunks, hybrid retrieval, source-labelled grounding and two separate evaluation conditions; its README includes a WebUI manual setup guide and supplied results. Attribute supplied historical evidence explicitly.

For MCP, both SDK and native WebUI API execution are proven. The recorded SDK experiment correctly answered the NIST LEW.DAT lag-5 value -0.90 but omitted the URL. The later saved native WebUI run completed the MCP call and included the source URL. Preserve both outcomes. This task remains separate from the document benchmark; no visual UI screenshot is available.

For operational status: WebUI knowledge ingestion, two presets and the smoking/mortality lookup are API-verified. The schedule question hallucinated weights despite a citation, and quiz feedback repeated a question rather than reliably grading. Say these limitations openly. The local visual UI still requires presenter rehearsal; do not imply that API checks produced a screen recording.

The default WebUI retrieval template was then found to allow answering from model knowledge when sources were missing. The supported course-only repair passed the final factual/source and missing-schedule smoke; earlier failures remain recorded. For the live interactive segment use **Exam Coach - Live Quiz (8B)** on `dolphin-llama3:8b`, explicitly separate from the Qwen scoreboard. The latest tested R-squared attempt was correctly graded but omitted its citation; an earlier run falsely cited L5 p13. Actual restart preservation passed in35.201 seconds, and a native MCP run after restart also succeeded. Check the saved preset prompt and attachment in the UI before presenting; the setup helper does not update an existing preset.

If a demo differs from the saved run: keep the response visible, state the difference, inspect evidence, then show the recorded run for comparison. Stochastic variation is part of the limitation. Do not retry until a preferred answer appears without disclosing retries.
