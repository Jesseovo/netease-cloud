import os
from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8080"))

# WeAPI encryption constants (public, embedded in the web client JS)
WEAPI_AES_NONCE = b"0CoJUm6Qyw8W8jud"
WEAPI_AES_IV = b"0102030405060708"
WEAPI_RSA_PUBKEY = (
    "010001"
)
WEAPI_RSA_MODULUS = (
    "00e0b509f6259df8642dbc35662901477df22677ec152b5ff68ace615bb7"
    "b725152b3ab17a876aea8a5aa76d2e417629ec4ee341f56135fccf695280"
    "104e0312ecbda92557c93870114af6c9d05c4f7f0c3685b7a46bee255932"
    "575cce10b424d813cfe4875d3e82047b97ddef52741d546b8e289dc6935b"
    "3ece0462db0a22b8e7"
)
WEAPI_SECRET_KEY = b"TA3YiYCfY2dDJQgg"
WEAPI_ENC_SEC_KEY = (
    "84ca47bca10bad09a68b04119c13015839b7b2b7aa106d1d2c46e10c947b26af"
    "b0aa1f89ee2f11e8327d3e8a0bb7e0dc7e07ad3e4a71395e35db0c8be7b2babb"
    "ef2e66cf2b53df5c10726024f48e1fd0e95c43ce9c04b57db01e2a13e80e4e14b"
    "0460e7e7e1e1a88e3dc8f80a5b0d6a030ef1e6ca1c8e0b0f1ef8f6c5a1d0c2a0"
)

NETEASE_REFERER = "https://music.163.com"
NETEASE_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

BASE_COOKIE = "os=pc; osver=Microsoft-Windows-10-Professional-build-10586-64bit; appver=2.10.11.201101; channel=netease; __remember_me=true;"
