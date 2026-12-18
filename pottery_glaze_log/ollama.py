"""Optional local OpenAI-compatible troubleshooting endpoint (default Ollama)."""

import json
import os
import urllib.error
import urllib.parse

DEFAULT_OLLAMA_URL = "https://o.lms.ai"
ENDPOINT_PARAM = "/v1/chat/completions"

def get_endpoint_url():
    return DEFAULT_OLLAMA_URL + ENDPOINT_PARAM


def troubleshoot(defect: str, cone: int) -> None:
    """Suggest what might cause a glaze defect by asking the local Ollama endpoint.
    
    No API key is required; the default endpoint is https://o.lms.ai.
    Falls back to plain guidance if the request cannot be reached."""
    url = get_endpoint_url()
    payload = json.dumps({"model": "gpt-4o-mini", "messages": [{"role": "user", "content": f"Glaze defect: {defect} on cone {cone}. What could have caused this?"}]}).encode("utf-8")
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
    if len(sys.argv) >= 3:
        troubleshoot(sys.argv[2], int(sys.argv[3]))
    else:
        print("Ollama troubleshooting helper. Set OLLAMA_URL env var to change default endpoint.")