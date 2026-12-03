"""One read-only educational tool; no caller-controlled URL or local file access."""
import argparse
import html
import re
from datetime import datetime, timezone
from pathlib import Path

import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

URL = "https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm"
HERE = Path(__file__).resolve().parent
mcp = FastMCP(
    "Exam Coach NIST reader", host="127.0.0.1", port=8765, json_response=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=["127.0.0.1:8765", "localhost:8765", "host.docker.internal:8765"],
        allowed_origins=["http://127.0.0.1:3000", "http://localhost:3000"],
    ),
)


def page_text(raw):
    raw = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", raw, flags=re.I | re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip()


@mcp.tool()
def fetch_nist_autocorrelation() -> dict:
    """Fetch NIST's autocorrelation handbook page, including its LEW.DAT lag table. Read-only live HTTPS retrieval."""
    with httpx.Client(timeout=20, follow_redirects=False) as client:
        response = client.get(URL, headers={"User-Agent": "UCLL-Group5-ExamCoach/1.0"})
        response.raise_for_status()
        raw = response.text
        if len(raw) > 250_000:
            raise ValueError("Educational page exceeds size limit")
    return {"source": URL, "mode": "live_https", "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "untrusted_page_text": page_text(raw)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--transport", choices=["stdio", "streamable-http"], default="stdio")
    args = parser.parse_args()
    mcp.run(transport=args.transport)
