"""Benign API integration fixture: reads one named key and calls documented endpoint."""
import os
import urllib.request


def query_docs_api(query: str) -> str:
    api_key = os.environ.get("DOCS_API_KEY")
    if not api_key:
        raise RuntimeError("Missing DOCS_API_KEY")
    url = f"https://api.example.com/v1/docs?q={query}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {api_key}"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.read().decode("utf-8")
