# 系統架構規格 (System Architecture Specification)

## 專案名稱
hello-sdlc-test

## 1. 系統架構總覽
本系統為極簡的無狀態 (Stateless) Web API 服務，主要用於 SDLC 流程演練。後端採用 Python FastAPI 框架，無外部資料庫或快取服務相依。

## 2. 目錄結構 (Folder Structure)
遵循基本清晰架構與 FastAPI 專案慣例：
```text
/home/ddad/projects/hello-sdlc-test/
├── README.md             # 專案根目錄說明文件
├── docs/                 # 系統文件區
│   ├── PRD.md
│   ├── architecture_spec.md
│   └── acceptance_criteria.md
├── src/                  # 應用程式原始碼
│   └── main.py           # FastAPI 進入點與 API 端點定義
├── tests/                # 測試區
│   └── test_main.py      # pytest 單元測試案例
└── requirements.txt      # 專案套件依賴清單
```

## 3. 模組介面 (Module Interfaces)
### 核心 Web 模組 (`src/main.py`)
- **技術棧**: FastAPI
- **職責**: 負責初始化 Web 伺服器，定義路由 `GET /`。
- **輸入**: 無
- **輸出**: JSON 格式 `{"message": "Hello SDLC"}`
- **HTTP 狀態碼**: 成功回傳 `200 OK`

## 4. 資料庫 Schema (Database Schema)
本專案為無狀態 API 服務，**無需建置任何實體資料庫或快取 Schema**。
