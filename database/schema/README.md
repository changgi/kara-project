# KARA v2.1 · 15차원 메타데이터 스키마 (실행 검증본)

논문 §3-4가 기술하는 아키텍처의 **실제 구현 SQL**. 2026.12 PostgreSQL 16.16에서 전체 실행 검증 완료 (프로덕션 타깃: PostgreSQL 18.x + PostGIS 3.6 — ../docker-compose.yml).

| 파일 | 내용 | 검증 |
|------|------|------|
| `01_schema.sql` | 코어 1 + 15차원 테이블(16개) + ENUM 3종 + 인덱스 7종(GIN·trgm) + 구체화 뷰 4개. PostGIS는 조건부 블록 — 없으면 lat/lon numeric으로 자동 동작 | ✅ ON_ERROR_STOP 통과 |
| `02_seed.sql` | 표준 문서 3건 시드 (광주 전문·트루먼-애치슨·인천상륙 — 불변 수치 정합) | ✅ 통과 |
| `03_verify.sql` | 검증 쿼리 10종 — 각각 '전통 서지로는 불가능한 질문' | ✅ 10/10 결과 반환 |

## 실행

```bash
createdb kara
psql -d kara -v ON_ERROR_STOP=1 -f 01_schema.sql
psql -d kara -v ON_ERROR_STOP=1 -f 02_seed.sql
psql -d kara -f 03_verify.sql
```

## 검증된 핵심 질의 (03_verify.sql 결과 발췌)

- **Q1** 1980년 5월 긴급도 최상위 문서 → 광주 전문 (0.98 / −0.78)
- **Q4** 출처별 재카탈로깅 현황 → nlk 0% / kara 100% (mv_integration_status)
- **Q7** 증거 연쇄 → urgency_score는 claude-opus-4-7 생성(machine), entities는 human_verified
- **Q9** Dublin Core 15요소 무손실 하향 매핑 (논문 §3.3)
- **Q10** NLK 기수집분 중 재카탈로깅 대기열 → 인천 계획서 (stage 2, NLK-NARA-554-1460)

## 주의

- `doc_age_years`는 생성 컬럼이 아니라 질의 시점 계산 (now()는 IMMUTABLE 아님)
- PostGIS 환경에서는 dim_geographical에 geom 컬럼·GiST 인덱스가 자동 추가되어 Q8을 ST_DWithin으로 교체 가능

— Soli Deo Gloria — · KARA Project v2.1 · 2026
