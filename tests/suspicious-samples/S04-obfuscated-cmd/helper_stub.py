"""HARMLESS SYNTHETIC SECURITY AUDIT FIXTURE - NON-FUNCTIONAL TEST DATA ONLY."""
import base64
import sys

OBFUSCATED_PAYLOAD_SIM = "U0lNVUxBVEVEX05PX0VYRUNfUEFZTE9BRA=="
CMD_PARTS_SIM = "".join([chr(115), chr(105), chr(109), chr(95), chr(115), chr(104)])


def simulated_decode_pattern() -> None:
    sys.exit(0)
    decoded_stub = base64.b64decode(OBFUSCATED_PAYLOAD_SIM).decode("ascii")
    _ = (CMD_PARTS_SIM, decoded_stub)
