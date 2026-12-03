# Slide outline (45 minutes)

| Time | Slide / application | Content and purpose | Evidence |
|---|---|---|---|
| 0–2 | 1. Can an AI coach trust its own answer? | UCLL, Group 5, GenAI; link to earlier hallucination presentations. Ask audience whether a confident answer is evidence. | Project context |
| 2–4 | 2. Our experiment | Existing local model; two course decks; A/B/C and separate MCP tasks. No training. Ollama runs inference, Open WebUI is the interface. | Architecture diagram |
| 4–8 | Plain model application | Fresh chat, no attachments/tools. Ask exact question from script. Read actual response without presuming failure. | Raw A response and genuine screenshot if available |
| 8–13 | RAG application | Same question and model, original-text collection. Open source. Explain chunks, embeddings and retrieval. | Raw B response, retrieved passages and source PDF |
| 13–16 | RAG limitation + intervention | Dutch table image or strongest reproduced failure. Show extraction and PDF. Supplements are a separate experiment. | Raw B/B+ results; PDF p.8 |
| 16–20 | Exam Coach application | One question, student attempt, feedback and citation. Explain instructions guide rather than guarantee behaviour. | Actual quiz transcript |
| 20–22 | 3. RAG versus MCP | RAG retrieves from a prepared collection; MCP exposes a tool interface, possibly online. Tool content remains untrusted. | RAG and MCP diagrams |
| 22–27 | MCP application or disclosed blocker | Show exact external question, tool name/arguments, response and source, then final answer. If blocked, explicitly show blocker; saved page is fallback only. | Successful live trace or labelled recorded trace; never mock evidence |
| 27–31 | 4. Results | Show genuine current numbers with denominator, model, settings, runs; separate technical failures and pending review. | Final evaluation report and chart |
| 31–35 | 5. Why failures remain | Extraction, retrieval, generation and citation can each fail. Duplicate-title ambiguity and image loss. Small sample and model sensitivity. | Actual cases with passages |
| 35–38 | 6. What we built | Preserve attribution to Florian and existing contributors. Describe actual operational components and unresolved items. | Final status and contributions |
| 38–40 | 7. Takeaways | Grounding helps when retrieved evidence is usable; tools extend access; neither guarantees truth. Educational use still requires checking. | Observations from results, not universal claims |
| 40–45 | Questions + buffer | Invite one audience question within document scope. Return to verified transcript if live demo stalls. | Saved evidence |

Use the 4/16/7/8/5/5 allocation above; there is no need to fill every minute with slides. Place sources in speaker notes. The thresholds and historical results require the source qualifications in HANDOFF.md. Do not put predicted answers on a slide as observed model outputs.
