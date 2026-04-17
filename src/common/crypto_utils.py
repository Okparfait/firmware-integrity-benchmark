# crypto_utils.py
import hashlib
def hash_firmware(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()
