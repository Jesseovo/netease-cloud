from fastapi import APIRouter

from app.client import netease_client

router = APIRouter(prefix="/api", tags=["user"])


@router.get("/user/{uid}")
async def user_detail(uid: int):
    """查询用户详情"""
    result = await netease_client.request(
        f"https://music.163.com/weapi/v1/user/detail/{uid}",
        {"csrf_token": netease_client.csrf_token},
        extract_cookies=True,
    )
    return result
