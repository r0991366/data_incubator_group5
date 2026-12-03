# Sources and reference policy

## Project evidence

- Repository: https://github.com/r0991366/data_incubator_group5 — inspected local history through `147fa6f` before completion edits.
- `../PROJECT_PLAN+CONTEXT.md`: objectives, course context and settled scope.
- `../test_questions.md`: question wording, answer key and rubric. Use documented source-verified corrections.
- `../data/raw/L5_Correlation.pdf`: original 22-page lecture deck; never modified.
- `../data/raw/L10_Statistical_Significance.pdf`: original 31-page lecture deck; never modified.
- `../data/extracted/`: extracted text, distinct from image transcriptions.
- `../data/supplements/L5_L10_images_as_text.txt`: hand transcription attributed by its header to Claude; a separate intervention.
- `../demo/02_rag/`: Florian's imported program, README, raw JSON and manually scored supplied runs. Historical model/settings and provenance are in these files.
- `../demo/01_plain_model/results.md`: supplied baseline, with unexpected tool-like content requiring scrutiny.
- `results/`: fresh execution evidence when populated. Cite exact run IDs in slides.

## Educational document origins (recorded by project)

- L5: https://data-incubator.webontwerp.ucll.be/slides/dsm/L5_%20Correlation.pdf
- L10: https://data-incubator.webontwerp.ucll.be/slides/dsm/L10_%20Statistical%20Significance.pdf
- Slide index: https://data-incubator.webontwerp.ucll.be/slides/

The decks credit Steven Skiena/Stony Brook (CSE 519 and CSE 591 respectively). Keep this attribution alongside UCLL project context. A URL in this list is provenance, not proof it remains accessible or that MCP fetched it.

## Official technical reference entry points

- Ollama: https://docs.ollama.com/
- Open WebUI: https://docs.openwebui.com/
- Open WebUI repository/version: https://github.com/open-webui/open-webui/tree/v0.13.5
- Open WebUI native MCP integration: https://docs.openwebui.com/features/extensibility/mcp/ — official guidance inspected during implementation on 3 December 2026; native Streamable HTTP support is documented since v0.6.31. Runtime proof for the pinned image must still be inspected separately.
- Open WebUI FAQ: https://docs.openwebui.com/faq/ — native HTTP support versus bridging for other transports.
- MCP specification: https://modelcontextprotocol.io/specification/
- Official MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk — installed dependency `mcp==1.28.0`; successful SDK trace identifies protocol negotiation and tool operations.
- Docker Compose: https://docs.docker.com/compose/
- NIST educational page used by the fixed MCP tool: https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm — actual live tool response and saved fallback contain the LEW.DAT lag-5 value -0.90.

These are reference entry points, not a claim that the document author validated their current contents or installed-version compatibility. The lead agent's version-specific research should record exact supporting pages and access date in the implementation notes. Prefer those verified references in final slides.
