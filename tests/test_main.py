import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root_success():
    """測試正常 GET 請求回傳 200 及正確 JSON 格式"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"message": "Hello SDLC"}

def test_method_not_allowed():
    """測試非 GET 請求打向 / 應該回傳 405"""
    response = client.post("/")
    assert response.status_code == 405

def test_not_found():
    """測試無效路由應該回傳 404"""
    response = client.get("/invalid_route_123")
    assert response.status_code == 404

def test_query_params_ignored():
    """測試夾帶未預期參數，仍正常回傳預設結果"""
    response = client.get("/?Message=123")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello SDLC"}
