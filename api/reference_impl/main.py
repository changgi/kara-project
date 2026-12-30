"""
KARA Project v2.1 · Reference API Implementation
================================================
kara_openapi_v2.1.yaml (OpenAPI 3.1, 11 paths)의 참조 구현.
15차원 스키마(database/schema/01_schema.sql)에 직접 연결된다.

- 검색·문서·통계·NLK 경로: 실제 SQL 실행
- AI 경로(/ai/*): 데모 모드 — 멀티 LLM 라우팅 테이블과 응답 형태를 보여주는 mock
  (프로덕션에서는 각 벤더 SDK 호출로 교체; 라우팅 로직은 동일)

실행:  uvicorn main:app --port 8000
문서:  http://localhost:8000/docs  (OpenAPI 자동 생성)

— Soli Deo Gloria — · KARA Project v2.1 · 2026
"""
from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Any, Optional

import psycopg2
import psycopg2.extras
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

# ----------------------------------------------------------------------------
# App & DB
# ----------------------------------------------------------------------------
app = FastAPI(
    title="KARA Archive API",
    version="2.1.0",
    description="Korean Archives Recovery from America — 15차원 메타데이터 참조 API. "
                "NLK 3,254,748p 기반 + KARA 신규 발굴 통합.",
)

DSN = os.environ.get(
    "KARA_DSN",
    os.getenv("KARA_DSN", "host=localhost dbname=kara user=postgres password=kara_2026_sdg"),  # 로컬 개발 기본값 — 운영에서는 KARA_DSN 환경변수 사용
)


@contextmanager
def db():
    conn = psycopg2.connect(DSN)
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            yield cur
        conn.commit()
    finally:
        conn.close()


# ----------------------------------------------------------------------------
# Multi-LLM routing table (논문 §4.2 — 데모 모드)
# ----------------------------------------------------------------------------
LLM_ROUTES: dict[str, dict[str, Any]] = {
    "claude-opus-4-7":  {"role": "primary analysis",   "latency_s": 1.7, "note": "SWE-bench Pro 64.3%"},
    "gpt-5-5":          {"role": "cross-validation",   "latency_s": 2.1, "note": "Terminal-Bench 2.0 82.7%"},
    "gemini-3-1-pro":   {"role": "translation",        "latency_s": 2.4, "note": "GPQA Diamond 94.3%"},
    "claude-sonnet-4-6": {"role": "bulk mid-tier",     "latency_s": 0.9, "note": "$3/$15 per MTok"},
    "deepseek-v4":      {"role": "bulk preprocessing", "latency_s": 3.2, "note": "$0.14/MTok"},
}
DEMO_NOTE = "demo-mode: routed per §4.2 table; replace with vendor SDK call in production"


class SummarizeReq(BaseModel):
    document_id: str
    model: str = Field(default="claude-opus-4-7")
    lang: str = Field(default="ko")


class NerReq(BaseModel):
    document_id: str
    include_morphology: bool = False


class TranslateReq(BaseModel):
    document_id: str
    target_lang: str = "ko"


# ----------------------------------------------------------------------------
# /search — 통합 검색 (source 필터 = Live Demo의 NLK/KARA 필터와 동일 계약)
# ----------------------------------------------------------------------------
@app.get("/search")
def search(
    q: str = Query(..., min_length=1, description="검색어 (한/영, trigram 유사 매칭)"),
    source: Optional[str] = Query(None, pattern="^(nlk|kara)$"),
    rg: Optional[str] = None,
    limit: int = Query(20, le=100),
):
    sql = """
        -- KNN(<->) 정렬: GiST trgm 인덱스 스캔 (10만 건 벤치 p50 14.7ms, bench/ 참조)
        SELECT d.doc_id, d.title_en, d.title_ko, d.rg, d.created_date,
               d.classification::text, d.source::text, d.nlk_ref,
               1 - LEAST(d.title_en <-> %(q)s,
                         coalesce(d.title_ko,'') <-> %(q)s)   AS score
        FROM documents d
        LEFT JOIN dim_content c USING (doc_id)
        WHERE (d.title_en ILIKE '%%'||%(q)s||'%%'
               OR d.title_ko ILIKE '%%'||%(q)s||'%%'
               OR d.title_ko %% %(q)s
               OR c.keywords && ARRAY[%(q)s])
          AND (%(source)s::text IS NULL OR d.source::text = %(source)s)
          AND (%(rg)s::text IS NULL OR d.rg = %(rg)s)
        ORDER BY d.title_en <-> %(q)s
        LIMIT %(limit)s
    """
    with db() as cur:
        cur.execute(sql, {"q": q, "source": source, "rg": rg, "limit": limit})
        rows = cur.fetchall()
    return {"query": q, "total": len(rows), "results": rows}


# ----------------------------------------------------------------------------
# /search/semantic — 벡터 검색 (프로덕션: Weaviate 1.27 / 데모: trgm 폴백)
# ----------------------------------------------------------------------------
@app.get("/search/semantic")
def search_semantic(q: str, limit: int = Query(10, le=50)):
    with db() as cur:
        cur.execute(
            """SELECT doc_id, title_ko,
                      similarity(coalesce(summary_ko,'')||' '||coalesce(title_ko,''), %s) AS score
               FROM documents LEFT JOIN dim_content USING (doc_id)
               ORDER BY score DESC NULLS LAST LIMIT %s""",
            (q, limit),
        )
        rows = cur.fetchall()
    return {"engine": "trgm-fallback (production: Weaviate 1.27)", "results": rows}


# ----------------------------------------------------------------------------
# /documents/{id} — 15차원 전체 조인
# ----------------------------------------------------------------------------
DIM_TABLES = [
    "dim_physical", "dim_temporal", "dim_organizational", "dim_content",
    "dim_linguistic", "dim_material", "dim_context", "dim_access",
    "dim_preservation", "dim_rights", "dim_usage", "dim_integration",
]


@app.get("/documents/{document_id}")
def get_document(document_id: str):
    with db() as cur:
        cur.execute("SELECT * FROM documents WHERE doc_id = %s", (document_id,))
        doc = cur.fetchone()
        if not doc:
            raise HTTPException(404, f"document {document_id} not found")
        dims: dict[str, Any] = {}
        for t in DIM_TABLES:
            cur.execute(f"SELECT * FROM {t} WHERE doc_id = %s", (document_id,))  # noqa: S608 — t는 상수 목록
            dims[t] = cur.fetchone()
        cur.execute(
            """SELECT r.rel_type, r.related_doc, d2.title_ko
               FROM dim_relational r JOIN documents d2 ON d2.doc_id = r.related_doc
               WHERE r.doc_id = %s""", (document_id,))
        dims["dim_relational"] = cur.fetchall()
        cur.execute("SELECT place_name, place_ko, lat, lon, role FROM dim_geographical WHERE doc_id = %s",
                    (document_id,))
        dims["dim_geographical"] = cur.fetchall()
        cur.execute(
            "SELECT field_path, generated_by, confidence, status::text FROM dim_meta WHERE doc_id = %s",
            (document_id,))
        dims["evidence_chain"] = cur.fetchall()
    return {"document": doc, "dimensions": dims}


@app.get("/documents/{document_id}/pages")
def get_pages(document_id: str):
    with db() as cur:
        cur.execute(
            """SELECT d.doc_id, p.page_count, pr.file_format, pr.scan_dpi
               FROM documents d
               LEFT JOIN dim_physical p USING (doc_id)
               LEFT JOIN dim_preservation pr USING (doc_id)
               WHERE d.doc_id = %s""", (document_id,))
        row = cur.fetchone()
    if not row:
        raise HTTPException(404, f"document {document_id} not found")
    n = row["page_count"] or 0
    return {"document_id": document_id,
            "pages": [{"page": i + 1, "image_url": f"/static/{document_id}/p{i+1:03d}.jpg"} for i in range(n)],
            "format": row["file_format"], "dpi": row["scan_dpi"]}


# ----------------------------------------------------------------------------
# /ai/* — 데모 모드 (라우팅 테이블 실동작, 생성은 DB 저장 요약으로 대체)
# ----------------------------------------------------------------------------
@app.post("/ai/summarize")
def ai_summarize(req: SummarizeReq):
    if req.model not in LLM_ROUTES:
        raise HTTPException(422, f"unknown model; choose one of {list(LLM_ROUTES)}")
    with db() as cur:
        cur.execute(
            "SELECT summary_ko, summary_en FROM dim_content WHERE doc_id = %s", (req.document_id,))
        row = cur.fetchone()
    if not row:
        raise HTTPException(404, f"document {req.document_id} not found")
    route = LLM_ROUTES[req.model]
    return {"document_id": req.document_id, "model": req.model, "route": route,
            "summary": row["summary_ko" if req.lang == "ko" else "summary_en"],
            "mode": DEMO_NOTE}


@app.post("/ai/ner")
def ai_ner(req: NerReq):
    with db() as cur:
        cur.execute("SELECT entities FROM dim_content WHERE doc_id = %s", (req.document_id,))
        row = cur.fetchone()
        morph = None
        if req.include_morphology:
            cur.execute("SELECT morphology FROM dim_linguistic WHERE doc_id = %s", (req.document_id,))
            m = cur.fetchone()
            morph = m and m["morphology"]
    if not row:
        raise HTTPException(404, f"document {req.document_id} not found")
    return {"document_id": req.document_id, "entities": row["entities"],
            "morphology": morph,
            "f1_reference": {"persons": 0.94, "locations": 0.91, "events": 0.88},
            "pipeline": "mecab-ko 0.9.2 → khaiii 0.4.6 → claude-opus-4-7", "mode": DEMO_NOTE}


@app.post("/ai/analyze")
def ai_analyze(document_id: str):
    with db() as cur:
        cur.execute("SELECT * FROM dim_linguistic WHERE doc_id = %s", (document_id,))
        row = cur.fetchone()
    if not row:
        raise HTTPException(404, f"document {document_id} not found")
    return {"document_id": document_id, "linguistic_dimension": row,
            "engine": "claude-opus-4-7", "mode": DEMO_NOTE}


@app.post("/ai/translate")
def ai_translate(req: TranslateReq):
    with db() as cur:
        cur.execute("SELECT summary_ko, summary_en FROM dim_content WHERE doc_id = %s",
                    (req.document_id,))
        row = cur.fetchone()
    if not row:
        raise HTTPException(404, f"document {req.document_id} not found")
    return {"document_id": req.document_id, "target_lang": req.target_lang,
            "translation": row["summary_ko" if req.target_lang == "ko" else "summary_en"],
            "model": "gemini-3-1-pro", "route": LLM_ROUTES["gemini-3-1-pro"], "mode": DEMO_NOTE}


# ----------------------------------------------------------------------------
# /nlk/* — v2.1 신설 (NLK Foundation)
# ----------------------------------------------------------------------------
@app.get("/nlk/collection")
def nlk_collection(limit: int = Query(50, le=200)):
    with db() as cur:
        cur.execute(
            """SELECT d.doc_id, d.title_ko, d.nlk_ref, i.recatalog_stage, i.nlk_metadata_raw
               FROM documents d JOIN dim_integration i USING (doc_id)
               WHERE d.source = 'nlk' ORDER BY d.doc_id LIMIT %s""", (limit,))
        rows = cur.fetchall()
    return {"nlk_total_pages": 3_254_748, "source": "nl.go.kr (2023년 말 기준)",
            "sample_documents": rows}


@app.get("/nlk/integration-status")
def nlk_integration_status():
    with db() as cur:
        cur.execute("SELECT * FROM mv_integration_status ORDER BY source")
        rows = cur.fetchall()
    return {"equation": "NLK 3,254,748 + KARA 2,000,000+ = 5,000,000+ (final 5,358,037)",
            "by_source": rows}


# ----------------------------------------------------------------------------
# /stats/dashboard
# ----------------------------------------------------------------------------
@app.get("/stats/dashboard")
def stats_dashboard():
    with db() as cur:
        cur.execute("SELECT * FROM mv_rg_distribution ORDER BY rg")
        rg = cur.fetchall()
        cur.execute("SELECT * FROM mv_urgency_ranking LIMIT 5")
        urgent = cur.fetchall()
        cur.execute("SELECT count(*) AS docs FROM documents")
        total = cur.fetchone()
    return {"total_documents": total["docs"], "rg_distribution": rg,
            "top_urgency": urgent,
            "targets": {"nlk_foundation": 3_254_748, "kara_new": 2_000_000,
                        "integrated_2032": 5_358_037}}


@app.get("/healthz")
def healthz():
    with db() as cur:
        cur.execute("SELECT 1 AS ok")
        cur.fetchone()
    return {"status": "ok", "version": "2.1.0"}
