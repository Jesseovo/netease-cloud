import asyncio
import json
import logging
import random
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.client import netease_client
from app.models.schemas import ListenRequest

router = APIRouter(prefix="/api", tags=["music"])
logger = logging.getLogger(__name__)


async def _get_personalized_playlists(limit: int = 100) -> list[int]:
    result = await netease_client.request(
        "https://music.163.com/weapi/personalized/playlist",
        {"limit": limit, "total": "true", "n": 1000},
        extract_cookies=True,
    )
    return [item["id"] for item in result.get("result", [])]


async def _get_recommend_playlists() -> list[int]:
    result = await netease_client.request(
        "https://music.163.com/weapi/v1/discovery/recommend/resource",
        {"csrf_token": netease_client.csrf_token},
    )
    return [item["id"] for item in result.get("recommend", [])]


async def _get_track_ids(playlist_id: int) -> list[int]:
    result = await netease_client.request(
        "https://music.163.com/weapi/v6/playlist/detail?csrf_token=",
        {"id": playlist_id, "n": 1000, "csrf_token": ""},
    )
    playlist = result.get("playlist", {})
    return [t["id"] for t in playlist.get("trackIds", [])]


def _build_play_log(track_id: int) -> dict:
    return {
        "action": "play",
        "json": {
            "download": 0,
            "end": "playend",
            "id": track_id,
            "sourceId": "",
            "time": 240,
            "type": "song",
            "wifi": 0,
        },
    }


@router.post("/sign")
async def daily_sign():
    """每日签到"""
    result = await netease_client.request(
        "https://music.163.com/weapi/point/dailyTask",
        {"type": 0},
        extract_cookies=True,
    )
    return result


@router.post("/daka")
async def daka(count: Optional[int] = Query(300, ge=100, le=1000)):
    """打卡刷歌 — 从推荐歌单收集歌曲并批量提交播放记录"""
    if not netease_client.is_logged_in:
        raise HTTPException(status_code=401, detail="Please login first")

    playlists = await _get_personalized_playlists(100)
    if not playlists:
        playlists = await _get_recommend_playlists()
    if not playlists:
        raise HTTPException(status_code=500, detail="No playlists available")

    all_track_ids: list[int] = []

    tasks = [_get_track_ids(playlists[random.randrange(len(playlists))]) for _ in range(20)]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    for r in results:
        if isinstance(r, list):
            all_track_ids.extend(r)
        if len(all_track_ids) >= count:
            break

    if len(all_track_ids) < count:
        extra_rounds = (count - len(all_track_ids)) // 200 + 1
        for _ in range(extra_rounds):
            pid = playlists[random.randrange(len(playlists))]
            try:
                ids = await _get_track_ids(pid)
                all_track_ids.extend(ids)
            except Exception:
                continue
            if len(all_track_ids) >= count:
                break

    track_ids = all_track_ids[:count]
    logs = [_build_play_log(tid) for tid in track_ids]

    batch_size = 200
    submitted = 0
    for i in range(0, len(logs), batch_size):
        batch = logs[i : i + batch_size]
        await netease_client.request(
            "http://music.163.com/weapi/feedback/weblog",
            {"logs": json.dumps(batch)},
        )
        submitted += len(batch)

    return {"code": 200, "count": submitted}


@router.post("/listen")
async def listen(req: ListenRequest):
    """刷单曲播放次数 — 指定歌单重复提交播放记录"""
    if not netease_client.is_logged_in:
        raise HTTPException(status_code=401, detail="Please login first")

    track_ids = await _get_track_ids(int(req.playlist_id))
    if not track_ids:
        raise HTTPException(status_code=404, detail="Playlist is empty or not found")

    logs: list[dict] = []
    for _ in range(req.times):
        for tid in track_ids:
            logs.append(_build_play_log(tid))

    batch_size = 200
    submitted = 0
    for i in range(0, len(logs), batch_size):
        batch = logs[i : i + batch_size]
        await netease_client.request(
            "http://music.163.com/weapi/feedback/weblog",
            {"logs": json.dumps(batch)},
        )
        submitted += len(batch)

    return {"code": 200, "count": submitted}
