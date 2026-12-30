-- ============================================================================
-- KARA v2.1 · Seed Data — 표준 문서(canonical documents) 3건
-- 수치는 논문 §5 및 CLAUDE.md 불변 수치와 정합 (광주 0.98/-0.78/0.72 등)
-- ============================================================================

BEGIN;

-- ---------- 1. 광주 발포 전문 (1980.05.21) — KARA 신규 발굴 ----------
INSERT INTO documents VALUES
('RG59-3303-F5-D1', 'Kwangju: Troops Fire on Civilians', '광주: 계엄군의 시민 발포',
 'RG 59', '3303', 'Folder 5', '1980-05-21', 'SECRET', '2005-12-15',
 'kara', NULL,
 'FLASH-SECRET-IMMEDIATE. ROK military forces opened fire with live ammunition on demonstrating civilians at the South Cholla Provincial Hall in Kwangju...', now())
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_physical VALUES
('RG59-3303-F5-D1', 'NARA II, College Park', 'Archives II', '231/47/12/02', 'Box 3303', 'Folder 5', 2, 38.996700, -76.928300)
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_temporal (doc_id, created_at_doc, received_at, declassified_at, mentioned_dates) VALUES
('RG59-3303-F5-D1', '1980-05-21 15:30+09', '1980-05-21 01:30-05', '2005-12-15',
 ARRAY[daterange('1980-05-18','1980-05-28')])
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_organizational VALUES
('RG59-3303-F5-D1', 'AMEMBASSY Seoul', 'US Ambassador (William Gleysteen)',
 'SECSTATE Washington', 'Secretary of State', ARRAY['WHITE HOUSE'], 'FLASH',
 '[{"order":1,"name":"William Gleysteen","role":"Ambassador"}]'::jsonb)
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_content VALUES
('RG59-3303-F5-D1', 342, 21,
 '{"persons":["William Gleysteen","Chun Doo-hwan"],"places":["Kwangju","South Cholla Provincial Hall","Seoul","Washington"],"events":["Gwangju Uprising","May 21 shooting"],"orgs":["ROK Army","US Embassy Seoul","State Department","Martial Law Command"]}'::jsonb,
 ARRAY['Kwangju','deliberate massacre','5·18','Martial Law'],
 '1980년 5월 21일 도청 앞 집단 발포를 미 대사관이 본국에 보고한 최초의 긴급 전문. "deliberate massacre" 표현 사용.',
 'First FLASH cable reporting the May 21 firing on civilians; uses the phrase "deliberate massacre".')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_linguistic VALUES
('RG59-3303-F5-D1', 0.72, 0.120, -0.78, 0.98,
 '{"must":4,"should":2}'::jsonb,
 '{"assertive":12,"directive":6,"expressive":3}'::jsonb,
 13, '{"tokens":418,"nouns":171}'::jsonb)
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_material VALUES
('RG59-3303-F5-D1', 'Telegram form', 'Teletype', NULL, ARRAY['FLASH','SECRET'], 'Telegram')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_geographical (doc_id, place_name, place_ko, lat, lon, role) VALUES
('RG59-3303-F5-D1', 'Kwangju', '광주', 35.160000, 126.850000, 'subject'),
('RG59-3303-F5-D1', 'Seoul', '서울', 37.566500, 126.978000, 'origin'),
('RG59-3303-F5-D1', 'Washington D.C.', '워싱턴', 38.907200, -77.036900, 'destination')
ON CONFLICT DO NOTHING;

INSERT INTO dim_context VALUES
('RG59-3303-F5-D1', 'chun', ARRAY['Gwangju Uprising','5·18'],
 '5·18 진상규명의 핵심 사료. 2005년 기밀 해제.')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_meta (doc_id, field_path, generated_by, model_ver, confidence, status) VALUES
('RG59-3303-F5-D1', 'dim_linguistic.urgency_score', 'claude-opus-4-7', '2026-04-16', 0.970, 'machine'),
('RG59-3303-F5-D1', 'dim_linguistic.sentiment_shift', 'claude-opus-4-7', '2026-04-16', 0.940, 'machine'),
('RG59-3303-F5-D1', 'dim_content.entities', 'claude-opus-4-7', '2026-04-16', 0.940, 'human_verified')
ON CONFLICT DO NOTHING;

INSERT INTO dim_access VALUES ('RG59-3303-F5-D1', 'open', NULL) ON CONFLICT DO NOTHING;
INSERT INTO dim_preservation VALUES ('RG59-3303-F5-D1', 400, 'TIFF', repeat('a', 64), '2026-07-01') ON CONFLICT DO NOTHING;
INSERT INTO dim_rights VALUES ('RG59-3303-F5-D1', 'US federal record', true, '공공누리 적용 검토') ON CONFLICT DO NOTHING;
INSERT INTO dim_usage VALUES ('RG59-3303-F5-D1', 0, 0, NULL) ON CONFLICT DO NOTHING;
INSERT INTO dim_integration (doc_id, recatalog_stage, pipeline_log) VALUES
('RG59-3303-F5-D1', 5, '{"completed":"2026-07-15","engine":"opus-4.7+mecab+khaiii"}'::jsonb)
ON CONFLICT (doc_id) DO NOTHING;

-- ---------- 2. 트루먼-애치슨 통화 각서 (1950.06.24) — KARA ----------
INSERT INTO documents VALUES
('RG59-4501-F2-D3', 'Memorandum of Telephone Conversation', '트루먼-애치슨 통화록',
 'RG 59', '4501', 'Folder 2', '1950-06-24', 'TOP SECRET', '1980-07-01',
 'kara', NULL,
 'Secretary Acheson telephoned the President at his residence in Independence, Missouri, at approximately 9:00 PM...', now())
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_linguistic VALUES
('RG59-4501-F2-D3', 0.62, 0.180, -0.45, 0.91,
 '{"must":6,"will":9}'::jsonb,
 '{"assertive":23,"directive":15,"commissive":6,"expressive":3}'::jsonb,
 12, '{"tokens":912,"nouns":340}'::jsonb)
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_content VALUES
('RG59-4501-F2-D3', 720, 47,
 '{"persons":["Harry S. Truman","Dean Acheson","John Muccio","Joseph Stalin"],"places":["Independence","Washington","Seoul","38th Parallel"],"events":["Korean War outbreak"],"orgs":["State Department","UN Security Council"]}'::jsonb,
 ARRAY['Korean War','Truman','Acheson','Invasion'],
 '한국전쟁 발발 첫날 미국 정부의 최초 공식 반응을 담은 통화록.',
 'First recorded U.S. reaction on the night the Korean War began.')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_context VALUES
('RG59-4501-F2-D3', 'war', ARRAY['Korean War'], 'NSC 긴급 소집과 유엔 안보리 결의 82호로 이어짐.')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_integration (doc_id, recatalog_stage) VALUES ('RG59-4501-F2-D3', 5)
ON CONFLICT (doc_id) DO NOTHING;

-- ---------- 3. 인천상륙작전 계획 (1950.09.12) — NLK 기수집 ----------
INSERT INTO documents VALUES
('RG554-1460-F8-D2', 'Operation Chromite - Final Plan', '인천상륙작전 최종 계획',
 'RG 554', '1460', 'Folder 8', '1950-09-12', 'TOP SECRET', '1975-01-01',
 'nlk', 'NLK-NARA-554-1460',
 'Operation CHROMITE will commence at 0630 hours on 15 September 1950 with amphibious assault on Inchon...', now())
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_integration (doc_id, recatalog_stage, nlk_metadata_raw) VALUES
('RG554-1460-F8-D2', 2,
 '{"nlk_id":"NLK-NARA-554-1460","orig_desc":"작전계획 문서 12면 및 지도 4매","collected":"2011"}'::jsonb)
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_content VALUES
('RG554-1460-F8-D2', 4820, 310,
 '{"persons":["Douglas MacArthur"],"places":["Inchon","Wolmido","Tokyo"],"events":["Inchon Landing"],"orgs":["X Corps","1st Marine Division","JCS"]}'::jsonb,
 ARRAY['Inchon','Chromite','MacArthur'],
 '맥아더의 인천상륙작전 최종 작전계획. NLK 2011년 수집, 재카탈로깅 2단계(번역) 진행 중.',
 'MacArthur''s final CHROMITE plan; NLK-acquired, re-cataloging at stage 2.')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_context VALUES
('RG554-1460-F8-D2', 'war', ARRAY['Korean War','Inchon Landing'], 'NLK 2011년 수집분. 재카탈로깅 대기열.')
ON CONFLICT (doc_id) DO NOTHING;

INSERT INTO dim_relational (doc_id, related_doc, rel_type) VALUES
('RG59-4501-F2-D3', 'RG554-1460-F8-D2', 'precedes'),
('RG59-4501-F2-D3', 'RG59-3303-F5-D1', 'same_collection')
ON CONFLICT DO NOTHING;

COMMIT;

REFRESH MATERIALIZED VIEW mv_rg_distribution;
REFRESH MATERIALIZED VIEW mv_yearly_counts;
REFRESH MATERIALIZED VIEW mv_urgency_ranking;
REFRESH MATERIALIZED VIEW mv_integration_status;
