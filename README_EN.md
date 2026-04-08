<p align="center">
  <h1 align="center">🎵 NetEase Cloud Music API</h1>
</p>

<p align="center">
  <b>Automate daily song listening, check-in, and more via NetEase Cloud Music's official interface</b>
</p>

<p align="center">
  📝 English&nbsp;&nbsp;|&nbsp;&nbsp;<a href="README.md">📝 中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
  <img src="https://img.shields.io/badge/Async-httpx-orange" />
</p>

---

## ✨ Features

| Feature | Description | Endpoint |
|---------|-------------|----------|
| 📱 Phone Login | Supports international country codes | `POST /api/login/phone` |
| 📧 Email Login | NetEase email login | `POST /api/login/email` |
| ✅ Login Check | Verify login status | `GET /api/check` |
| 👤 User Detail | Query user profile | `GET /api/user/{uid}` |
| 📋 Daily Sign-in | Auto check-in for XP | `POST /api/sign` |
| 🎶 Song Boost | Auto-listen 300 songs | `POST /api/daka` |
| 🔁 Play Count | Repeat a playlist | `POST /api/listen` |

## 🚀 Quick Start

### Requirements

- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Jesseovo/netease-cloud.git
cd netease-cloud

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Configure environment
cp .env.example .env

# 4. Start the server
python run.py
```

Visit `http://localhost:8080` to see the welcome page 🎉

## 📖 API Documentation

Interactive docs are auto-generated once the server is running:

- **Swagger UI**: `http://localhost:8080/docs`
- **ReDoc**: `http://localhost:8080/redoc`

### Endpoint Details

#### 📱 Phone Login

```
POST /api/login/phone
Content-Type: application/json

{
  "phone": "13800138000",
  "password": "your_md5_password",
  "countrycode": "86"
}
```

#### 📧 Email Login

```
POST /api/login/email
Content-Type: application/json

{
  "email": "user@163.com",
  "password": "your_md5_password"
}
```

#### ✅ Check Login Status

```
GET /api/check
```

#### 👤 User Detail

```
GET /api/user/12345678
```

#### 📋 Daily Sign-in

```
POST /api/sign
```

#### 🎶 Song Boost (Daka)

```
POST /api/daka?count=300
```

`count` is optional, range 100–1000, default 300.

#### 🔁 Boost Play Count

```
POST /api/listen
Content-Type: application/json

{
  "id": "playlist_id",
  "time": 1
}
```

### 🔄 Legacy Compatibility

The old PHP-style query parameters are still supported for easy migration:

```
GET /legacy?do=login&uin=phone&pwd=password&countrycode=86
GET /legacy?do=email&uin=email&pwd=password
GET /legacy?do=sign
GET /legacy?do=daka
GET /legacy?do=check
GET /legacy?do=detail&uid=user_id
GET /legacy?do=listen&id=playlist_id&time=count
```

## 🏗️ Project Structure

```
netease-cloud/
├── app/
│   ├── main.py          # FastAPI application entry
│   ├── config.py        # Configuration constants
│   ├── crypto.py        # WeAPI encryption module
│   ├── client.py        # Async HTTP client
│   ├── routers/
│   │   ├── auth.py      # Authentication routes
│   │   ├── user.py      # User routes
│   │   └── music.py     # Music routes
│   └── models/
│       └── schemas.py   # Data models
├── run.py               # Startup script
├── requirements.txt     # Dependencies
├── .env.example         # Environment variables example
└── README.md
```

## 🔧 Improvements Over Legacy

| Aspect | Legacy (PHP) | New (Python/FastAPI) |
|--------|-------------|----------------------|
| ⚡ Concurrency | curl_multi (blocking) | asyncio + httpx (true async) |
| 📦 Structure | Single file ~600 lines | Modular layered architecture |
| 🔒 Type Safety | None | Pydantic model validation |
| 📖 Documentation | None | Auto-generated Swagger / ReDoc |
| 🛡️ Error Handling | Almost none | Unified exception middleware |
| 🔑 Security | Plain-text cookies | Env vars + secure cookie mgmt |

## 📜 Inspired By

- [Binaryify/NeteaseCloudMusicApi](https://github.com/Binaryify/NeteaseCloudMusicApi)
- [ZainCheung/netease-cloud-api](https://github.com/ZainCheung/netease-cloud-api)

## ⚠️ Disclaimer

All scripts and software in this project are **for personal learning and development testing only**. All `NetEase Cloud` related trademarks belong to NetEase, Inc. Do not use for commercial or illegal purposes. The author is not responsible for any legal disputes.

## 📄 License

[MIT License](LICENSE)
