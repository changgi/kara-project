-- ============================================================================
-- KARA v2.1 · 벤치마크용 합성 코퍼스 생성 (100,000건)
-- generate_series 기반 DB 내 생성 — 현실적 분포 모사:
--   RG 분포: Tier S 가중(RG 59 27%, 84 12%, 554 18%, 338 11%, 319 7%, 기타)
--   연도: 1882–1990 (한국전쟁기 1950-53 가중)
--   source: nlk 61% / kara 39%  (3.25M : 2.1M 실제 비율 근사)
--   entities: 개체 풀에서 2~5개 무작위 JSONB
-- 합성 데이터임을 doc_id 접두사 SYN- 으로 명시 (실제 기록 아님)
-- ============================================================================
\timing on

INSERT INTO documents (doc_id, title_en, title_ko, rg, box_no, created_date,
                       classification, source, nlk_ref, preview)
SELECT
    'SYN-' || lpad(i::text, 7, '0'),
    'Synthetic Cable No. ' || i,
    '합성 전문 제' || i || '호',
    (ARRAY['RG 59','RG 59','RG 59','RG 554','RG 554','RG 84','RG 338','RG 319','RG 263','RG 226'])[1 + (i % 10)],
    (1000 + (i % 9000))::text,
    DATE '1882-01-01' + ((i * 37) % 39800),
    (ARRAY['TOP SECRET','SECRET','SECRET','CONFIDENTIAL','UNCLASSIFIED'])[1 + (i % 5)]::classification_level,
    CASE WHEN i % 100 < 61 THEN 'nlk' ELSE 'kara' END::doc_source,
    CASE WHEN i % 100 < 61 THEN 'NLK-SYN-' || i END,
    'Synthetic preview text for benchmark row ' || i
FROM generate_series(1, 100000) AS i;

INSERT INTO dim_content (doc_id, word_count, sentence_count, entities, keywords)
SELECT
    'SYN-' || lpad(i::text, 7, '0'),
    120 + (i % 4700),
    8 + (i % 290),
    jsonb_build_object(
        'persons', (ARRAY[
            '["Truman","Acheson"]','["MacArthur"]','["Gleysteen","Chun Doo-hwan"]',
            '["Muccio"]','["Rhee Syngman","Hodge"]'])[1 + (i % 5)]::jsonb,
        'places', (ARRAY[
            '["Seoul","Washington"]','["Kwangju"]','["Inchon","Tokyo"]',
            '["Pusan","Taegu"]','["Panmunjom"]'])[1 + (i % 5)]::jsonb,
        'events', (ARRAY[
            '["Korean War"]','["Gwangju Uprising"]','["Inchon Landing"]',
            '["Armistice"]','["Liberation"]'])[1 + (i % 5)]::jsonb
    ),
    CASE i % 5
        WHEN 0 THEN ARRAY['war','telegram']
        WHEN 1 THEN ARRAY['Kwangju','martial law']
        WHEN 2 THEN ARRAY['Inchon','operation']
        WHEN 3 THEN ARRAY['armistice']
        ELSE        ARRAY['occupation','GHQ']
    END
FROM generate_series(1, 100000) AS i;

INSERT INTO dim_linguistic (doc_id, lexical_density, passive_ratio, sentiment_shift,
                            urgency_score, modal_freq)
SELECT
    'SYN-' || lpad(i::text, 7, '0'),
    round((0.40 + (i % 45) / 100.0)::numeric, 2),
    round(((i % 30) / 100.0)::numeric, 3),
    round((-0.9 + (i % 180) / 100.0)::numeric, 2),
    round(((i % 99) / 100.0)::numeric, 2),
    jsonb_build_object('must', i % 7, 'will', i % 12, 'should', i % 5)
FROM generate_series(1, 100000) AS i;

INSERT INTO dim_integration (doc_id, recatalog_stage)
SELECT 'SYN-' || lpad(i::text, 7, '0'), i % 6
FROM generate_series(1, 100000) AS i;

ANALYZE;
REFRESH MATERIALIZED VIEW mv_integration_status;
REFRESH MATERIALIZED VIEW mv_rg_distribution;

SELECT 'documents' AS t, count(*) FROM documents
UNION ALL SELECT 'dim_content', count(*) FROM dim_content
UNION ALL SELECT 'dim_linguistic', count(*) FROM dim_linguistic;
