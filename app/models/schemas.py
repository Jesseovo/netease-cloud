from pydantic import BaseModel, Field
from typing import Optional


class PhoneLoginRequest(BaseModel):
    phone: str = Field(..., description="手机号")
    password: str = Field(..., description="密码 (MD5)")
    countrycode: str = Field("86", description="国际区号")


class EmailLoginRequest(BaseModel):
    email: str = Field(..., description="邮箱地址")
    password: str = Field(..., description="密码 (MD5)")


class ListenRequest(BaseModel):
    playlist_id: str = Field(..., description="歌单 ID", alias="id")
    times: int = Field(1, description="重复播放次数", alias="time", ge=1, le=100)

    model_config = {"populate_by_name": True}


class APIResponse(BaseModel):
    code: int
    message: Optional[str] = None
    data: Optional[dict] = None


class DakaResponse(BaseModel):
    code: int = 200
    count: int = 0
