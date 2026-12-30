-- ============================================================================
-- KARA Project v2.1 · 15-Dimensional Metadata Schema
-- ----------------------------------------------------------------------------
-- Target  : PostgreSQL 18.x + PostGIS 3.6 (production, docker-compose 참조)
-- Verified: PostgreSQL 16+ (PostGIS 없이도 전체 실행 가능 — 조건부 블록 처리)
-- Design  : 논문 §3 "15차원 메타데이터 아키텍처" 구현체
--           - 15개 정규화 테이블 + 4개 구체화 뷰
--           - D4/D5 가변 필드는 JSONB, D8 지리 필드는 PostGIS(가용 시)
--           - 모든 AI 생성 값은 증거 연쇄(generated_by/confidence/verified)
-- License : Open source (KARA Project) · Soli Deo Gloria
-- ============================================================================

-- ---------- Extensions ----------
CREATE EXTENSION IF NOT EXISTS pg_trgm;      -- 한국어 유사 문자열 검색
CREATE EXTENSION IF NOT EXISTS btree_gin;    -- 복합 GIN 인덱스

-- PostGIS는 프로덕션 전용: 없으면 건너뛰고 lat/lon numeric으로 동작
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_available_extensions WHERE name = 'postgis') THEN
        EXECUTE 'CREATE EXTENSION IF NOT EXISTS postgis';
        RAISE NOTICE 'PostGIS enabled — D8 geometry columns will be added';
    ELSE
        RAISE NOTICE 'PostGIS not available — D8 falls back to numeric lat/lon (verification mode)';
    END IF;
END $$;

-- ---------- ENUM types ----------
DO $$ BEGIN
    CREATE TYPE doc_source AS ENUM ('nlk', 'kara', 'integrated');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
    CREATE TYPE classification_level AS ENUM
        ('TOP SECRET', 'SECRET', 'CONFIDENTIAL', 'RESTRICTED', 'UNCLASSIFIED');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

DO $$ BEGIN
    CREATE TYPE verify_status AS ENUM ('machine', 'human_verified', 'disputed');
EXCEPTION WHEN duplicate_object THEN NULL; END $$;

-- ============================================================================
-- CORE: documents — 모든 차원 테이블의 부모
-- ============================================================================
CREATE TABLE IF NOT EXISTS documents (
    doc_id        text PRIMARY KEY,              -- 예: 'RG59-3303-F5-D1'
    title_en      text NOT NULL,
    title_ko      text,
    rg            text NOT NULL,                 -- Record Group, 예: 'RG 59'
    box_no        text,
    folder_no     text,
    created_date  date,
    classification classification_level,
    declassified_date date,
    source        doc_source NOT NULL DEFAULT 'kara',  -- D15 통합 차원의 핵심 키
    nlk_ref       text,                          -- NLK 수집본 참조번호 (source='nlk')
    preview       text,
    inserted_at   timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE documents IS 'KARA 15차원 코어. source=nlk는 NLK 3,254,748p 기수집분, kara는 신규 발굴분';

-- ============================================================================
-- D1 물리적 (12계층)
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_physical (
    doc_id      text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    facility    text,          -- 'NARA II, College Park'
    building    text,
    stack_loc   text,          -- '231/47/12/02'
    box_label   text,
    folder_label text,
    page_count  int,
    repo_lat    numeric(9,6),  -- 소장처 좌표
    repo_lon    numeric(9,6)
);

-- ============================================================================
-- D2 시간적 (20계층)
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_temporal (
    doc_id          text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    created_at_doc  timestamptz,   -- 문서 생산 시각 (타임존 포함)
    received_at     timestamptz,
    filed_at        timestamptz,
    declassified_at date,
    mentioned_dates daterange[]    -- 본문에 언급된 시점들
    -- 문서 연령은 질의 시점 계산: EXTRACT(YEAR FROM age(now(), created_at_doc))
    -- (now()는 IMMUTABLE이 아니므로 생성 컬럼 불가 — PG 문서 5.4절)
);

-- ============================================================================
-- D3 조직적 (25계층)
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_organizational (
    doc_id        text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    sender        text,
    sender_role   text,
    receiver      text,
    receiver_role text,
    cc_list       text[],
    precedence    text,          -- 'FLASH', 'IMMEDIATE', 'ROUTINE'
    approval_chain jsonb         -- [{order, name, role}]
);

-- ============================================================================
-- D4 내용적 (30계층) — 가변 구조는 JSONB
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_content (
    doc_id         text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    word_count     int,
    sentence_count int,
    entities       jsonb,   -- {"persons":[...], "places":[...], "events":[...], "orgs":[...]}
    keywords       text[],
    summary_ko     text,
    summary_en     text
);

-- ============================================================================
-- D5 언어적 (40계층) — 논문 §5 사례 수치의 저장처
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_linguistic (
    doc_id            text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    lexical_density   numeric(4,2),   -- 광주 0.72, 트루먼 0.62
    passive_ratio     numeric(5,3),
    sentiment_shift   numeric(4,2),   -- 광주 -0.78
    urgency_score     numeric(4,2),   -- 광주 0.98
    modal_freq        jsonb,          -- {"must": 4, "will": 87}
    speech_acts       jsonb,          -- {"assertive":23,"directive":15,...}
    readability_grade int,
    morphology        jsonb           -- Mecab-ko/khaiii 토큰 통계
);

-- ============================================================================
-- D6 물질적
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_material (
    doc_id     text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    paper_type text,
    ink_type   text,
    machine    text,         -- 'Underwood Standard'
    stamps     text[],
    format     text          -- 'Telegram', 'Memorandum', 'Operational Order'
);

-- ============================================================================
-- D7 관계적 — 문서 간 그래프 간선
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_relational (
    rel_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    doc_id      text NOT NULL REFERENCES documents ON DELETE CASCADE,
    related_doc text NOT NULL REFERENCES documents ON DELETE CASCADE,
    rel_type    text NOT NULL,   -- 'reply_to', 'precedes', 'cites', 'same_event'
    UNIQUE (doc_id, related_doc, rel_type)
);

-- ============================================================================
-- D8 지리적 — 내용 속 지명 (PostGIS 가용 시 geometry 추가)
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_geographical (
    geo_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    doc_id     text NOT NULL REFERENCES documents ON DELETE CASCADE,
    place_name text NOT NULL,
    place_ko   text,
    lat        numeric(9,6),
    lon        numeric(9,6),
    role       text             -- 'subject', 'origin', 'destination'
);

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'postgis') THEN
        EXECUTE 'ALTER TABLE dim_geographical ADD COLUMN IF NOT EXISTS geom geometry(Point, 4326)
                 GENERATED ALWAYS AS (ST_SetSRID(ST_MakePoint(lon::float8, lat::float8), 4326)) STORED';
        EXECUTE 'CREATE INDEX IF NOT EXISTS idx_geo_gist ON dim_geographical USING gist (geom)';
    END IF;
END $$;

-- ============================================================================
-- D9 맥락적 · D10 메타(증거 연쇄) · D11 접근 · D12 보존 · D13 권리 · D14 활용
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_context (
    doc_id       text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    period_tag   text,          -- 'war', 'chun', 'japanese', ...
    event_tags   text[],        -- ['Korean War', 'Gwangju Uprising']
    historical_note text
);

CREATE TABLE IF NOT EXISTS dim_meta (
    meta_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    doc_id       text NOT NULL REFERENCES documents ON DELETE CASCADE,
    field_path   text NOT NULL,            -- 예: 'dim_linguistic.urgency_score'
    generated_by text NOT NULL,            -- 'claude-opus-4-7', 'human:kyle'
    model_ver    text,
    confidence   numeric(4,3),
    status       verify_status NOT NULL DEFAULT 'machine',
    verified_by  text,
    verified_at  timestamptz,
    UNIQUE (doc_id, field_path)
);
COMMENT ON TABLE dim_meta IS '증거 연쇄: 사람 기술이 기계 기술을 항상 덮어쓸 수 있게 하는 책임성 계층 (논문 §3.1 원칙 3)';

CREATE TABLE IF NOT EXISTS dim_access (
    doc_id        text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    public_level  text NOT NULL DEFAULT 'open',   -- 'open','restricted','embargo'
    embargo_until date
);

CREATE TABLE IF NOT EXISTS dim_preservation (
    doc_id        text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    scan_dpi      int,
    file_format   text,
    checksum_sha256 char(64),
    scanned_at    date
);

CREATE TABLE IF NOT EXISTS dim_rights (
    doc_id       text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    rights_note  text,
    us_pd        boolean,       -- 미 연방정부 저작물 PD 여부
    kr_note      text
);

CREATE TABLE IF NOT EXISTS dim_usage (
    doc_id      text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    view_count  bigint NOT NULL DEFAULT 0,
    cite_count  int NOT NULL DEFAULT 0,
    last_viewed timestamptz
);

-- ============================================================================
-- D15 통합 — NLK/KARA 재카탈로깅 진행 상태
-- ============================================================================
CREATE TABLE IF NOT EXISTS dim_integration (
    doc_id             text PRIMARY KEY REFERENCES documents ON DELETE CASCADE,
    recatalog_stage    int NOT NULL DEFAULT 0 CHECK (recatalog_stage BETWEEN 0 AND 5),
        -- 0=미착수, 1=OCR검증, 2=번역, 3=형태소, 4=의미분석, 5=완료 (논문 §4.1 파이프라인)
    pipeline_log       jsonb,
    nlk_metadata_raw   jsonb     -- NLK 원 서지 (무손실 보존 — §3.3 하향 매핑의 역방향)
);

-- ============================================================================
-- Indexes (논문 §3.4의 4중 최적화 중 ①②)
-- ============================================================================
CREATE INDEX IF NOT EXISTS idx_content_entities ON dim_content USING gin (entities);
CREATE INDEX IF NOT EXISTS idx_ling_modal      ON dim_linguistic USING gin (modal_freq);
CREATE INDEX IF NOT EXISTS idx_doc_title_trgm  ON documents USING gin (title_en gin_trgm_ops);
-- KNN 유사 검색(ORDER BY title <-> q)은 GIN이 아닌 GiST만 인덱스 정렬 가능.
-- 10만 건 벤치: similarity() 정렬 254ms → <-> + GiST 14.7ms (p50, 17배). bench/ 참조.
CREATE INDEX IF NOT EXISTS idx_doc_title_trgm_gist ON documents USING gist (title_en gist_trgm_ops);
CREATE INDEX IF NOT EXISTS idx_doc_titleko_trgm_gist ON documents USING gist (title_ko gist_trgm_ops);
CREATE INDEX IF NOT EXISTS idx_doc_titleko_trgm ON documents USING gin (title_ko gin_trgm_ops);
CREATE INDEX IF NOT EXISTS idx_doc_source      ON documents (source);
CREATE INDEX IF NOT EXISTS idx_doc_rg_date     ON documents (rg, created_date);
CREATE INDEX IF NOT EXISTS idx_ctx_tags        ON dim_context USING gin (event_tags);

-- ============================================================================
-- Materialized Views (논문 §3.4 최적화 ③ — 4개)
-- ============================================================================
CREATE MATERIALIZED VIEW IF NOT EXISTS mv_rg_distribution AS
SELECT rg, source, count(*) AS docs, sum(p.page_count) AS pages
FROM documents d LEFT JOIN dim_physical p USING (doc_id)
GROUP BY rg, source
WITH DATA;

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_yearly_counts AS
SELECT EXTRACT(YEAR FROM created_date)::int AS yr, source, count(*) AS docs
FROM documents WHERE created_date IS NOT NULL
GROUP BY 1, 2
WITH DATA;

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_urgency_ranking AS
SELECT d.doc_id, d.title_ko, d.created_date, l.urgency_score, l.sentiment_shift
FROM documents d JOIN dim_linguistic l USING (doc_id)
WHERE l.urgency_score IS NOT NULL
ORDER BY l.urgency_score DESC
WITH DATA;

CREATE MATERIALIZED VIEW IF NOT EXISTS mv_integration_status AS
SELECT source,
       count(*)                                        AS total_docs,
       count(*) FILTER (WHERE i.recatalog_stage = 5)   AS enriched,
       round(100.0 * count(*) FILTER (WHERE i.recatalog_stage = 5) / count(*), 1) AS pct
FROM documents d LEFT JOIN dim_integration i USING (doc_id)
GROUP BY source
WITH DATA;

-- — Soli Deo Gloria — KARA Project v2.1 · 2026
