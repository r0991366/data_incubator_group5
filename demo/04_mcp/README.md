# Demo 4: actual read-only MCP retrieval

## Verified evidence

`evidence/run_20261202T235343Z.json` records a successful live run: Ollama `qwen2.5:3b` received the external-information question, selected `fetch_nist_autocorrelation` through native tool calling, the official MCP SDK initialized a real stdio MCP session, discovered its tool, called it, received live HTTPS page data, and returned that data to the model. The answer was the correct LEW.DAT lag-5 autocorrelation, **-0.90**. It omitted the explicitly requested URL citation. Both success and limitation remain unedited in the JSON. This single task is not part of the 12-question lecture benchmark and is not a general tool-use success rate.

`evidence/streamable_http_smoke.json` separately verifies MCP initialize, tools/list and tools/call over **Streamable HTTP** against the local endpoint. It does not by itself prove a WebUI conversation invoked the tool. A harmless SDK `ClosedResourceError` can appear in the server log when the smoke client's standalone SSE reader disconnects; the client completed initialization and tool call successfully.

**Native WebUI execution also verified through its supported APIs:** `evidence/webui_mcp_20261203T000408Z.json` and `evidence/webui_mcp_20261203T000510Z.json` contain saved WebUI conversations with completed `function_call` entries marked `tool_type: mcp`, live page tool output and a correct final answer **including the NIST URL**. Open the latest saved conversation at http://localhost:3000/c/d0331361-bd77-4fd6-a821-9441ef21e815 after signing in. The two earlier direct API attempts (`000204Z`, `000246Z`) discovered the tool and returned a model tool decision but did not execute it; both remain preserved and labelled incomplete. WebUI's native execution loop requires saved-chat metadata, which the final script supplies. These are API checks, not visual browser checks.

The saved HTML and text are a **manual fallback** captured from the page, not a live invocation. No fallback is silently substituted by the server.

## Source and why it is external

Fixed URL: https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm

The NIST Engineering Statistics Handbook explains autocorrelation and supplies a LEW.DAT lag table. The lecture decks discuss autocorrelation but do not contain this NIST data set and its lag-5 value. An initial attempt to use the UCLL page failed verified HTTPS certificate validation in this environment; verification was not disabled. NIST was selected as the stable educational alternative.

## Install once, from repository root (PowerShell)

```powershell
uv venv --python 3.11 .venv-mcp
uv pip install --python .venv-mcp/Scripts/python.exe -r demo/04_mcp/requirements.txt
```

The isolated environment uses official `mcp==1.28.0`; its HTTP dependency performs verified HTTPS. No cloud model API is used. Network access is required only to fetch the educational page.

## Reliable terminal demonstration

```powershell
.\.venv-mcp\Scripts\python.exe demo/04_mcp/run_demo.py --model qwen2.5:3b
```

This client starts and stops its own stdio MCP server. It prints the actual result and writes a timestamped evidence JSON. Open the JSON to inspect `initialize`, `tools_list`, `model_tool_decision.message.tool_calls`, `tool_calls[].mcp_result` and `final_model_response`. A model refusal to call the tool is recorded as unsuccessful rather than hidden.

Exact question:

> Consult the live NIST autocorrelation handbook page. In its LEW.DAT example, what is the autocorrelation at lag 5? Cite the URL.

## Native Open WebUI path

The project pins WebUI **v0.13.5**. [Official Open WebUI MCP documentation](https://docs.openwebui.com/features/extensibility/mcp/) describes native Streamable HTTP support beginning in v0.6.31, so no MCP-to-OpenAPI proxy is needed. The installed backend's native connection and actual tool execution have now been verified independently as described above.

Start the server in a separate PowerShell window:

```powershell
.\.venv-mcp\Scripts\python.exe demo/04_mcp/server.py --transport streamable-http
```

It binds **127.0.0.1:8765**, endpoint **http://127.0.0.1:8765/mcp**. Keep this window open; Ctrl+C stops it. A background launch can use `Start-Process -WindowStyle Hidden`; do not bind it to a public interface to work around connectivity problems.

In WebUI's administrator Settings → Integrations → External Tool Servers, the **Exam Coach NIST reader** connection has already been saved as **MCP (Streamable HTTP)**, URL **http://host.docker.internal:8765/mcp**. Docker-to-host forwarding and native MCP discovery were verified on this laptop. No credentials are needed for this read-only localhost tool. Select `qwen2.5:3b`, enable the connection in a fresh chat, choose native tool/function calling if the UI offers that setting, and ask the exact question above. Inspect the tool event and final answer. These click instructions still require visual browser verification; the backend API run is proven.

To configure the connection idempotently and repeat a saved WebUI conversation:

```powershell
python scripts/webui_mcp.py
```

This uses `scripts/configure_webui.py`'s local login helper and ignored `.env`; credentials are never written to evidence. It preserves any other tool-server connections, verifies discovery and asserts a completed MCP call, correct value and source URL in the saved response.

HTTP protocol smoke test (server must be running):

```powershell
.\.venv-mcp\Scripts\python.exe demo/04_mcp/smoke_http.py
```

If Docker cannot reach the host loopback server, preserve the working stdio demonstration and label the WebUI path blocked. Do not claim the terminal evidence is a WebUI screenshot.

## Restrictions and trust boundary

The tool accepts **no arguments** and fetches exactly one hard-coded HTTPS URL. Redirects are disabled, timeout is 20 seconds, and accepted content is limited to 250 KB. It exposes no filesystem, shell, editing or administrative action. DNS rebinding protection remains enabled with only the local server names and local WebUI origins allowed. Retrieved text is explicitly marked untrusted, and the model is instructed to ignore instructions inside it. The model can still fail to follow instructions or omit citations, as observed.

## Fallback labels for the presenter

1. **Successful live MCP invocation:** run the command now and inspect the new trace.
2. **Recorded successful MCP invocation:** show the preserved timestamped trace and unedited answer.
3. **Manual saved-page fallback:** open `evidence/nist_autocorrelation_saved.html` or `.txt`; explicitly state no current tool call was made.

No screen recording or WebUI MCP screenshot was created by this component. Consult the presentation screenshot index for later UI evidence.
