# 驗收標準與邊界條件 (Acceptance Criteria & Edge Cases)

## 專案名稱
hello-sdlc-test

## 1. 功能驗收標準 (Functional Acceptance Criteria)
1. **API 回應驗證**：伺服器啟動後，使用 HTTP GET 請求訪問 `/` 端點，必須精準回傳 HTTP 狀態碼 `200`，且 Response Body 為 `{"message": "Hello SDLC"}`（需為 JSON 格式）。

## 2. 非功能驗收標準 (Non-functional Acceptance Criteria)
1. **自動化測試**：專案內需具備 `tests/test_main.py` 單元測試檔，執行 `pytest` 指令必須 100% 通過 (PASS)。測試需涵蓋狀態碼檢查與 JSON 內容驗證。
2. **靜態分析**：程式碼需符合 `ruff` 靜態檢查規範，不得有錯誤或警告。

## 3. 極端邊界條件 (Edge Cases)
供 QA 團隊參考與驗證之異常情境：
1. **非預期之 HTTP 請求方法 (Invalid HTTP Method)**：以 `POST`, `PUT`, `DELETE` 等非 `GET` 方法存取 `/` 端點，系統需能依靠 FastAPI 內建機制正確捕捉，並回傳 `405 Method Not Allowed`，不可拋出 500 錯誤。
2. **無效路徑 (Path Not Found)**：存取未定義之路由路徑 (例如 `/api`, `/health`)，應正常回傳 `404 Not Found`。
3. **攜帶多餘參數 (Unexpected Parameters)**：GET 請求若帶有無意義的 Query String 或 Body (如 `/?test=1`)，系統應忽略並正常回傳 `200 OK`，不受干擾。
