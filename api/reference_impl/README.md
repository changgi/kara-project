# KARA v2.1 · FastAPI 참조 구현 (실호출 검증본)

`kara_openapi_v2.1.yaml`(11 paths)의 **동작하는 참조 구현**. 15차원 스키마(`../schema/`)에 직접 연결되며, 2026.12 로컬 PostgreSQL 16.16 + FastAPI 0.169에서 **통합 테스트 15/15 통과**.

## 실행

```bash
# 1) DB 준비 (schema 폴더 참조)
createdb kara
psql -d kara -f ../schema/01_schema.sql -f ../schema/02_seed.sql

# 2) 서버
pip install -r requirements.txt
KARA_DSN="host=localhost dbname=kara user=postgres password=***" \
  uvicorn main:app --port 8000

# 3) 전수 테스트 + 자동 문서
python test_api.py          # 11개 경로 실호출 15항목 검증
open http://localhost:8000/docs
```

## 구현 범위 (11/11 paths)

| 경로 | 구현 | 비고 |
|------|------|------|
| GET /search | **실 SQL** | source(nlk/kara)·rg 필터, trgm 유사 매칭 — Live Demo와 동일 계약 |
| GET /search/semantic | 폴백 | trgm 폴백 명시 (프로덕션: Weaviate 1.27) |
| GET /documents/{id} | **실 SQL** | 15차원 전체 조인 + 관계망 + 지리 + **증거 연쇄** |
| GET /documents/{id}/pages | **실 SQL** | 페이지 매니페스트 |
| POST /ai/summarize | 데모 모드 | **멀티 LLM 라우팅 테이블 실동작** (미지 모델 422), 생성은 DB 저장 요약 |
| POST /ai/ner | 데모 모드 | entities + 형태소(morphology) + F1 참조치 |
| POST /ai/analyze · /ai/translate | 데모 모드 | D5 차원 반환 / Gemini 라우팅 |
| GET /nlk/collection | **실 SQL** | NLK 기수집분 + nlk_metadata_raw |
| GET /nlk/integration-status | **실 SQL** | mv_integration_status 구체화 뷰 |
| GET /stats/dashboard | **실 SQL** | RG 분포·긴급도 랭킹·통합 목표 |

데모 모드 = AI 생성만 mock(응답에 `mode` 필드로 명시), 라우팅·검증·DB 조회는 실동작. 프로덕션 전환 시 벤더 SDK 호출부만 교체.

## 검증 하이라이트 (test_api.py 출력)

- `/documents/RG59-3303-F5-D1` → urgency **0.98** / sentiment **−0.78** / 증거 연쇄 3필드
- `/search?q=Inchon&source=nlk` → NLK-NARA-554-1460 정확 필터
- `/ai/summarize model=gemini-3-1-pro` → translation 라우트 반환, `gpt-99` → 422
- `/nlk/integration-status` → "NLK 3,254,748 + KARA 2,000,000+ = 5,000,000+ (final 5,358,037)"

— Soli Deo Gloria — · KARA Project v2.1 · 2026
