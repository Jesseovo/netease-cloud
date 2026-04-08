<p align="center">
  <h1 align="center">🎵 网易云音乐升级 API</h1>
</p>

<p align="center">
  <b>通过调用官方接口，实现网易云音乐每日自动刷歌、签到等功能</b>
</p>

<p align="center">
  <a href="README_EN.md">📝 English</a>&nbsp;&nbsp;|&nbsp;&nbsp;📝 中文
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
  <img src="https://img.shields.io/badge/Async-httpx-orange" />
</p>

---

## ✨ 功能特性

| 功能 | 描述 | 接口 |
|------|------|------|
| 📱 手机登录 | 支持国际区号 | `POST /api/login/phone` |
| 📧 邮箱登录 | 网易邮箱登录 | `POST /api/login/email` |
| ✅ 登录检查 | 验证登录状态 | `GET /api/check` |
| 👤 用户详情 | 查询用户信息 | `GET /api/user/{uid}` |
| 📋 每日签到 | 自动签到领经验 | `POST /api/sign` |
| 🎶 打卡刷歌 | 自动听满 300 首 | `POST /api/daka` |
| 🔁 刷播放次数 | 指定歌单重复播放 | `POST /api/listen` |

## 🚀 快速开始

### 环境要求

- Python 3.10+
- pip

### 安装

```bash
# 1. 克隆仓库
git clone https://github.com/Jesseovo/netease-cloud.git
cd netease-cloud

# 2. 安装依赖
pip install -r requirements.txt

# 3. (可选) 配置环境变量
cp .env.example .env

# 4. 启动服务
python run.py
```

服务启动后访问 `http://localhost:8080` 即可看到欢迎页面 🎉

## 📖 API 文档

启动服务后，可通过以下地址访问自动生成的交互式文档：

- **Swagger UI**：`http://localhost:8080/docs`
- **ReDoc**：`http://localhost:8080/redoc`

### 接口详情

#### 📱 手机号登录

```
POST /api/login/phone
Content-Type: application/json

{
  "phone": "13800138000",
  "password": "your_md5_password",
  "countrycode": "86"
}
```

#### 📧 邮箱登录

```
POST /api/login/email
Content-Type: application/json

{
  "email": "user@163.com",
  "password": "your_md5_password"
}
```

#### ✅ 检查登录状态

```
GET /api/check
```

#### 👤 用户详情

```
GET /api/user/12345678
```

#### 📋 每日签到

```
POST /api/sign
```

#### 🎶 打卡刷歌

```
POST /api/daka?count=300
```

`count` 参数可选，范围 100–1000，默认 300。

#### 🔁 刷单曲播放次数

```
POST /api/listen
Content-Type: application/json

{
  "id": "歌单ID",
  "time": 1
}
```

### 🔄 旧版兼容

同时支持旧版 PHP API 的参数格式，方便迁移：

```
GET /legacy?do=login&uin=手机号&pwd=密码&countrycode=86
GET /legacy?do=email&uin=邮箱&pwd=密码
GET /legacy?do=sign
GET /legacy?do=daka
GET /legacy?do=check
GET /legacy?do=detail&uid=用户ID
GET /legacy?do=listen&id=歌单ID&time=次数
```

## 🏗️ 项目结构

```
netease-cloud/
├── app/
│   ├── main.py          # FastAPI 应用入口
│   ├── config.py        # 配置常量
│   ├── crypto.py        # WeAPI 加密模块
│   ├── client.py        # 异步 HTTP 客户端
│   ├── routers/
│   │   ├── auth.py      # 认证路由
│   │   ├── user.py      # 用户路由
│   │   └── music.py     # 音乐路由
│   └── models/
│       └── schemas.py   # 数据模型
├── run.py               # 启动脚本
├── requirements.txt     # 依赖列表
├── .env.example         # 环境变量示例
└── README.md
```

## 🔧 对比旧版的改进

| 维度 | 旧版 (PHP) | 新版 (Python/FastAPI) |
|------|-----------|----------------------|
| ⚡ 并发 | curl_multi 同步阻塞 | asyncio + httpx 真正异步 |
| 📦 结构 | 单文件 ~600 行 | 模块化分层架构 |
| 🔒 类型 | 无类型检查 | Pydantic 模型校验 |
| 📖 文档 | 无 API 文档 | 自动生成 Swagger / ReDoc |
| 🛡️ 错误 | 几乎没有 | 统一异常处理中间件 |
| 🔑 安全 | Cookie 明文传递 | 环境变量 + 安全 Cookie 管理 |

## 📜 灵感来源

- [Binaryify/NeteaseCloudMusicApi](https://github.com/Binaryify/NeteaseCloudMusicApi)
- [ZainCheung/netease-cloud-api](https://github.com/ZainCheung/netease-cloud-api)

## ⚠️ 声明

本项目的所有脚本及软件**仅用于个人学习开发测试**，所有 `网易云` 相关字样版权属于网易公司，勿用于商业及非法用途，如产生法律纠纷与本人无关。

## 📄 开源协议

[MIT License](LICENSE)
