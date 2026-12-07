"""Benign web scraper fixture: fetches user-supplied HTTPS URLs with TLS verification."""
from urllib.parse import urlparse
import urllib.request


def fetch_public_doc(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS URLs are permitted")
    req = urllib.request.Request(url, headers={"User-Agent": "DocScraper/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return resp.read().decode("utf-8", errors="replace")
