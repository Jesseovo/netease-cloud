"""NetEase Cloud Music API — FastAPI application."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse, JSONResponse

from app.client import netease_client
from app.routers import auth, music, user

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)


@asynccontextmanager
async def lifespan(application: FastAPI):
    yield
    await netease_client.close()


app = FastAPI(
    title="NetEase Cloud Music API",
    description="网易云音乐升级 API — 重构版",
    version="2.0.0",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(music.router)


# ── Welcome page ──────────────────────────────────────────────────────────

WELCOME_HTML = """\
<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>NetEase Cloud Music API</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    min-height: 100vh; display: flex; align-items: center; justify-content: center;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
  }
  .card {
    background: rgba(255,255,255,0.12); backdrop-filter: blur(12px);
    border-radius: 16px; padding: 48px 56px; text-align: center;
    box-shadow: 0 8px 32px rgba(0,0,0,0.18);
  }
  h1 { font-size: 2rem; margin-bottom: 12px; }
  p  { font-size: 1.05rem; opacity: 0.9; margin-bottom: 24px; }
  a  {
    display: inline-block; padding: 10px 28px; border-radius: 8px;
    background: rgba(255,255,255,0.2); color: #fff; text-decoration: none;
    transition: background 0.2s;
  }
  a:hover { background: rgba(255,255,255,0.35); }
  .links { display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }
</style>
</head>
<body>
  <div class="card">
    <h1>🎵 NetEase Cloud Music API</h1>
    <p>服务已成功运行！</p>
    <div class="links">
      <a href="/docs">📖 API 文档 (Swagger)</a>
      <a href="/redoc">📚 API 文档 (ReDoc)</a>
    </div>
  </div>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def welcome():
    return WELCOME_HTML


# ── Legacy compatibility route (?do=xxx) ──────────────────────────────────

@app.api_route("/legacy", methods=["GET", "POST"], include_in_schema=False)
async def legacy_compat(
    request: Request,
    do: str = Query(""),
    uin: str = Query(""),
    pwd: str = Query(""),
    countrycode: str = Query("86"),
    uid: str = Query(""),
    id: str = Query(""),
    time: int = Query(1),
):
    """Backward-compatible endpoint: mimics the old PHP ?do=xxx interface."""
    from app.models.schemas import PhoneLoginRequest, EmailLoginRequest, ListenRequest

    if do == "login":
        return await auth.login_by_phone(PhoneLoginRequest(phone=uin, password=pwd, countrycode=countrycode))
    elif do == "email":
        return await auth.login_by_email(EmailLoginRequest(email=uin, password=pwd))
    elif do == "sign":
        return await music.daily_sign()
    elif do == "daka":
        return await music.daka()
    elif do == "check":
        return await auth.check_login()
    elif do == "detail":
        return await user.user_detail(int(uid))
    elif do == "listen":
        return await music.listen(ListenRequest(id=id, time=time))
    else:
        return HTMLResponse(WELCOME_HTML)


# ── Global exception handler ─────────────────────────────────────────────

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logging.getLogger(__name__).error("Unhandled error: %s", exc, exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"code": 500, "message": str(exc)},
    )
