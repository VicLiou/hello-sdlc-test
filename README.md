# Hello SDLC Test

> 這是一個展示 SDLC 自動化流水線的極簡 FastAPI 專案。

---

## 🏛️ 專案架構 (Architecture & Directory Structure)

請根據實際產出的目錄結構描繪樹狀圖，讓接手開發者一目瞭然：

```text
.
├── src/                # 核心程式碼
│   └── main.py
├── tests/              # 測試案例
│   └── test_main.py
├── docs/               # 規格書與 QA 報告
├── requirements.txt    # 依賴套件清單
└── README.md           # 專案指南 (本文件)
```

---

## ⚙️ 環境建置 (Prerequisites & Installation)

請提供最直接的快速啟動指令，確保任何人複製貼上皆可運行：

1. **建立並啟動虛擬環境**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. **安裝依賴套件**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 啟動與使用 (Usage)

列出啟動服務的指令以及預期的結果。

**啟動服務**：
```bash
uvicorn src.main:app --reload
```

**測試端點**：
打開瀏覽器或使用 curl 訪問 `http://127.0.0.1:8000/`，應返回：
```json
{"message": "Hello SDLC"}
```

---

## 🧪 測試與驗證 (Testing & Quality Assurance)

本專案嚴格遵守測試驅動與代碼品質規範：

**執行單元測試 (Pytest)**：
```bash
pytest
```

**執行靜態檢查 (Ruff)**：
```bash
ruff check .
```

---

## 🤖 維護聲明 (Maintainer Info)
- **開發者**: DDAD SDLC PG Bot
- **流水線**: 本專案由 SDLC 自動化開發流水線產出。
- **維護規範**: 後續開發者在新增功能或調整架構時，**必須**同步維護與更新此 README 文件。
