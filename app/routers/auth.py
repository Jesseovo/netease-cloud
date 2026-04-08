from fastapi import APIRouter, HTTPException

from app.client import netease_client
from app.models.schemas import PhoneLoginRequest, EmailLoginRequest

router = APIRouter(prefix="/api", tags=["auth"])


@router.post("/login/phone")
async def login_by_phone(req: PhoneLoginRequest):
    """手机号登录"""
    result = await netease_client.request(
        "https://music.163.com/weapi/login/cellphone",
        {
            "phone": req.phone,
            "countrycode": req.countrycode,
            "password": req.password,
            "rememberLogin": "true",
        },
        extract_cookies=True,
    )
    if result.get("code") != 200:
        raise HTTPException(status_code=401, detail=result.get("message", "Login failed"))
    return result


@router.post("/login/email")
async def login_by_email(req: EmailLoginRequest):
    """邮箱登录"""
    result = await netease_client.request(
        "https://music.163.com/weapi/login",
        {
            "username": req.email,
            "password": req.password,
            "rememberLogin": "true",
        },
        extract_cookies=True,
    )
    if result.get("code") != 200:
        raise HTTPException(status_code=401, detail=result.get("message", "Login failed"))
    return result


@router.get("/check")
async def check_login():
    """检查登录状态（通过 follow 接口验证）"""
    if not netease_client.is_logged_in:
        return {"code": -1, "message": "Not logged in"}

    result = await netease_client.request(
        "https://music.163.com/weapi/user/follow/0",
        {"csrf_token": netease_client.csrf_token},
        extract_cookies=True,
    )
    return {"code": result.get("code", -1)}
