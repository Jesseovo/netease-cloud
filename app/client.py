"""Async HTTP client for NetEase Cloud Music WeAPI."""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any

import httpx

from app.config import BASE_COOKIE, NETEASE_REFERER, NETEASE_USER_AGENT
from app.crypto import weapi_encrypt

logger = logging.getLogger(__name__)

_REQUEST_TIMEOUT = 15.0


class NetEaseClient:
    """Wraps httpx.AsyncClient with WeAPI encryption and cookie management."""

    def __init__(self) -> None:
        self._cookies: dict[str, str] = {}
        self._client: httpx.AsyncClient | None = None

    async def _ensure_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(
                timeout=_REQUEST_TIMEOUT,
                verify=False,
                headers={
                    "Referer": NETEASE_REFERER,
                    "User-Agent": NETEASE_USER_AGENT,
                },
            )
        return self._client

    def _build_cookie_header(self) -> str:
        parts = [BASE_COOKIE]
        if csrf := self._cookies.get("__csrf"):
            parts.append(f"__csrf={csrf}")
        if music_u := self._cookies.get("MUSIC_U"):
            parts.append(f"MUSIC_U={music_u}")
        return "; ".join(parts)

    @property
    def is_logged_in(self) -> bool:
        return bool(self._cookies.get("MUSIC_U"))

    @property
    def csrf_token(self) -> str:
        return self._cookies.get("__csrf", "")

    async def request(
        self,
        url: str,
        payload: dict[str, Any],
        *,
        extract_cookies: bool = False,
    ) -> dict[str, Any]:
        client = await self._ensure_client()
        encrypted = weapi_encrypt(payload)

        response = await client.post(
            url,
            data=encrypted,
            headers={"Cookie": self._build_cookie_header()},
        )

        if extract_cookies:
            for key in ("MUSIC_U", "__csrf"):
                if val := response.cookies.get(key):
                    self._cookies[key] = val

        try:
            return response.json()
        except json.JSONDecodeError:
            text = response.text
            if "{" in text:
                start = text.index("{")
                end = text.rindex("}") + 1
                return json.loads(text[start:end])
            return {"code": 500, "message": "Invalid response from server"}

    async def request_many(
        self,
        url: str,
        payloads: list[dict[str, Any]],
        *,
        concurrency: int = 50,
    ) -> list[dict[str, Any]]:
        """Fire many requests concurrently with a semaphore to limit parallelism."""
        sem = asyncio.Semaphore(concurrency)

        async def _one(p: dict) -> dict:
            async with sem:
                return await self.request(url, p)

        return await asyncio.gather(*[_one(p) for p in payloads])

    async def close(self) -> None:
        if self._client and not self._client.is_closed:
            await self._client.aclose()


netease_client = NetEaseClient()
