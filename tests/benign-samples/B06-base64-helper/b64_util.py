"""Benign Base64 utility fixture: pure string encoding/decoding without execution sinks."""
import base64


def encode_basic_auth(username: str, token_placeholder: str) -> str:
    raw = f"{username}:{token_placeholder}".encode("utf-8")
    return "Basic " + base64.b64encode(raw).decode("ascii")


def decode_utf8(payload: str) -> str:
    return base64.b64decode(payload.encode("ascii")).decode("utf-8")
