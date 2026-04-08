"""WeAPI encryption: mirrors the browser's AES-CBC double encryption + fixed RSA key."""

import base64
import json
from Crypto.Cipher import AES
from app.config import (
    WEAPI_AES_IV,
    WEAPI_AES_NONCE,
    WEAPI_SECRET_KEY,
    WEAPI_ENC_SEC_KEY,
)


def _pad(data: bytes) -> bytes:
    """PKCS7 padding to AES block size (16)."""
    pad_len = 16 - len(data) % 16
    return data + bytes([pad_len] * pad_len)


def _aes_encrypt(plaintext: bytes, key: bytes) -> str:
    cipher = AES.new(key, AES.MODE_CBC, WEAPI_AES_IV)
    return base64.b64encode(cipher.encrypt(_pad(plaintext))).decode()


def weapi_encrypt(payload: dict) -> dict:
    """Encrypt a dict payload for the WeAPI.

    Two rounds of AES-128-CBC:
      1. plaintext  -> AES(nonce)  -> first_cipher
      2. first_cipher -> AES(secretKey) -> params
    Plus a fixed encSecKey (matches the hardcoded secretKey).
    """
    text = json.dumps(payload, separators=(",", ":"))
    first = _aes_encrypt(text.encode(), WEAPI_AES_NONCE)
    params = _aes_encrypt(first.encode(), WEAPI_SECRET_KEY)
    return {"params": params, "encSecKey": WEAPI_ENC_SEC_KEY}
