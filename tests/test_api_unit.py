"""FastAPI 참조 구현 테스트 — TestClient 기반 (서버 수동 기동 불필요).

DB(15차원 스키마 + 시드)가 없으면 전체 skip — CI에서는 postgres 서비스가 공급한다.
test_api.py(실호출 스크립트)의 pytest 승격판: 핵심 계약 10항목.
— Soli Deo Gloria — · KARA Project v2.1
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "api" / "reference_impl"))

try:
    import main as app_module
    import psycopg2
    conn = psycopg2.connect(app_module.DSN)
    conn.close()
    DB_OK = True
except Exception:
    DB_OK = False

pytestmark = pytest.mark.skipif(not DB_OK, reason="kara DB 미가용 (스키마+시드 적용 후 실행)")

if DB_OK:
    from fastapi.testclient import TestClient
    client = TestClient(app_module.app)


def test_healthz():
    assert client.get("/healthz").json()["status"] == "ok"


def test_search_korean():
    j = client.get("/search", params={"q": "광주"}).json()
    assert j["total"] >= 1
    assert j["results"][0]["doc_id"] == "RG59-3303-F5-D1"


def test_search_source_filter_nlk():
    j = client.get("/search", params={"q": "Inchon", "source": "nlk"}).json()
    assert all(r["source"] == "nlk" for r in j["results"])
    assert j["results"][0]["nlk_ref"] == "NLK-NARA-554-1460"


def test_document_fifteen_dimensions():
    j = client.get("/documents/RG59-3303-F5-D1").json()
    ling = j["dimensions"]["dim_linguistic"]
    assert float(ling["urgency_score"]) == 0.98
    assert float(ling["sentiment_shift"]) == -0.78
    assert len(j["dimensions"]["evidence_chain"]) >= 3


def test_llm_routing_table():
    j = client.post("/ai/summarize",
                    json={"document_id": "RG59-3303-F5-D1", "model": "gemini-3-1-pro"}).json()
    assert j["route"]["role"] == "translation"
    assert "demo-mode" in j["mode"]          # 정직성 계약


def test_unknown_model_rejected_422():
    r = client.post("/ai/summarize", json={"document_id": "RG59-3303-F5-D1", "model": "gpt-99"})
    assert r.status_code == 422


def test_ner_f1_reference():
    j = client.post("/ai/ner", json={"document_id": "RG59-3303-F5-D1"}).json()
    assert j["f1_reference"] == {"persons": 0.94, "locations": 0.91, "events": 0.88}


def test_nlk_integration_equation():
    j = client.get("/nlk/integration-status").json()
    assert "5,358,037" in j["equation"]


def test_dashboard_targets():
    j = client.get("/stats/dashboard").json()
    t = j["targets"]
    assert t["nlk_foundation"] + 2_103_289 == t["integrated_2032"]   # 산술 정합


def test_missing_document_404():
    assert client.get("/documents/NO-SUCH-DOC").status_code == 404
