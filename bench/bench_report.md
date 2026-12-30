# KARA v2.1 · 질의 성능 벤치마크 보고서

> 논문 §3.4 "복합 다차원 질의 100ms 이하" 주장의 실측 검증 · 2026.12
> 코퍼스: 합성 100,000건(documents+dim_content+dim_linguistic, 105MB) · 각 쿼리 30회(워밍업 3회 제외)
> 환경: PostgreSQL 16.16 로컬 단일 세션·웜 캐시 — 프로덕션(PG 18.x·읽기복제·500만 건)과 다르며, 합성 데이터는 분포가 균질해 실데이터보다 유리할 수도 불리할 수도 있다(아래 Q2가 그 예).

## 1차 측정 (p50/p95/max, ms)

| 쿼리 | p50 | p95 | 판정 |
|------|----:|----:|------|
| Q1 JSONB containment (GIN) | 11.8 | 15.3 | ✅ |
| **Q2 trgm 유사 제목 + similarity() 정렬** | **254.2** | **279.3** | **❌ 주장 위반** |
| Q3 복합 다차원 (source+RG+기간+긴급도) | 1.5 | 1.7 | ✅ |
| Q4 JSONB 수치 필터+집계 | 19.2 | 21.3 | ✅ |
| Q5 구체화 뷰 | 0.1 | 0.1 | ✅ |

## Q2 진단과 처방

**진단**: `WHERE title % q ORDER BY similarity(title, q)` 는 % 후보 선별에만 GIN을 쓰고 **정렬은 전 후보 재계산** — 균질한 제목 10만 건에서 후보가 폭발. GIN trgm은 `<->`(거리) 정렬을 인덱스로 지원하지 않는다.

**처방**: `gist_trgm_ops` 인덱스 + `ORDER BY title <-> q LIMIT k` (KNN 인덱스 스캔).

| 버전 | p50 | p95 | 실행계획 |
|------|----:|----:|---------|
| 처방 전 | 254.2 | 279.3 | Bitmap Heap + 전 후보 similarity 정렬 |
| **처방 후 (KNN+GiST)** | **14.7** | **15.4** | **Index Scan (Order By: title <-> q)** |

**17배 개선 · 정확도 확인**(질의 'No. 4213' → top1 = SYN-0004213) · 최종 **5/5 쿼리 p95 < 100ms**.

## 반영된 변경

1. `schema/01_schema.sql` — GiST trgm 인덱스 2종(영문·한글 제목) 공식 추가, 벤치 근거 주석
2. `api/main.py` `/search` — similarity() 정렬 → KNN(`<->`) 정렬 전환, 회귀 테스트 15/15 유지
3. 클린 DB 재적용 검증 통과

## 재현

```bash
createdb kara_bench
psql -d kara_bench -f ../schema/01_schema.sql
psql -d kara_bench -f bench_seed.sql     # 10만 건 합성(약 2초)
python3 bench_run.py
```

— Soli Deo Gloria — · KARA Project v2.1 · 2026
