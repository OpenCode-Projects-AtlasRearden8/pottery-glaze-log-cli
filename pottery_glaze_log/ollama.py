"""Optional local OpenAI-compatible troubleshooting endpoint (default Ollama)."""

import json
import os
import urllib.error
import urllib.request

DEFAULT_OLLAMA_URL = "http://localhost:11434"
ENDPOINT_SUFFIX = "/v1/chat/completions"


def get_endpoint_url(base_url=None):
    """Return the full chat-completions URL, using base_url or OLLAMA_URL or the Ollama default."""
    if base_url is None:
        base_url = os.environ.get("OLLAMA_URL", DEFAULT_OLLAMA_URL)
    return base_url.rstrip("/") + ENDPOINT_SUFFIX


def troubleshoot(defect: str, cone: int, base_url=None) -> None:
    """Suggest what might cause a glaze defect by asking the local Ollama endpoint.

    No API key is required. The endpoint can be overridden via base_url,
    OLLAMA_URL, or defaults to the Ollama default (http://localhost:11434).
    Falls back to plain local guidance if the request cannot be reached."""
    url = get_endpoint_url(base_url)
    payload = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": f"Glaze defect: {defect} on cone {cone}. What could have caused this?"}
        ],
    }).encode("utf-8")
    try:
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            print(f"[Ollama] Troubleshooting response:\n{body}")
    except Exception as exc:
        print(f"[Ollama] Endpoint unreachable ({exc}); falling back to local guidance.")
        _local_guidance(defect, cone)


def _local_guidance(defect: str, cone: int) -> None:
    guidance_map = {
        "crawling": "Check bisque dustiness, glaze thickness, and clay content before applying.",
        "pinholing": "Ensure proper mixing, avoid underfiring, and reduce flux excess.",
        "crazing": "Match thermal expansion of clay and glaze; fire through full range of cone.",
        "shivering": "Reduce firing temperature or adjust glaze to lower expansion rate.",
        "blistering": "Avoid overfiring; add more clay body or slow cooling.",
        "dunting": "Control heating/cooling rates around quartz inversion (~573 C); use gradual ramps.",
    }
    print(f"[Local] For '{defect}' at cone {cone}: {guidance_map.get(defect, 'See KNOWN_DEFECTS() for details.')}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 4:
        base_url = sys.argv[3] if len(sys.argv) > 3 else None
        troubleshoot(sys.argv[2], int(sys.argv[1]), base_url)
    else:
        print("Usage: python3 -m pottery_glaze_log.ollama <defect> <cone> [endpoint]")
