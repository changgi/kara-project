-- ============================================================================
-- KARA v2.1 · 검증 쿼리 — 논문 §3.2 "질의 우선" 원칙의 실증
-- 각 쿼리는 '전통 서지로는 불가능한 질문'에 답한다
-- ============================================================================

-- Q1. [D5] 1980년 5월 전문 중 긴급도 최상위·감성 최저 문서 (논문 §5.1 질의)
SELECT d.doc_id, d.title_ko, l.urgency_score, l.sentiment_shift
FROM documents d JOIN dim_linguistic l USING (doc_id)
WHERE d.created_date BETWEEN '1980-05-01' AND '1980-05-31'
ORDER BY l.urgency_score DESC, l.sentiment_shift ASC
LIMIT 3;

-- Q2. [D5-JSONB] 법조동사 must가 4회 이상 등장하는 문서
SELECT doc_id, modal_freq->>'must' AS must_count
FROM dim_linguistic
WHERE (modal_freq->>'must')::int >= 4;

-- Q3. [D4-GIN] 개체에 'Kwangju'가 포함된 문서 (JSONB containment)
SELECT d.doc_id, d.title_ko
FROM documents d JOIN dim_content c USING (doc_id)
WHERE c.entities @> '{"places":["Kwangju"]}'::jsonb;

-- Q4. [D15] 출처별 재카탈로깅 진행 현황 (NLK vs KARA — 구체화 뷰)
SELECT * FROM mv_integration_status ORDER BY source;

-- Q5. [trgm] 한국어 제목 유사 검색 — '광주 발포' (오타 포함 질의 상정)
SELECT doc_id, title_ko, similarity(title_ko, '광주 발포') AS sim
FROM documents
WHERE title_ko % '광주 발포'
ORDER BY sim DESC;

-- Q6. [D7] 트루먼-애치슨 통화록에서 출발하는 문서 관계망
SELECT r.rel_type, d2.title_ko AS related_title
FROM dim_relational r JOIN documents d2 ON d2.doc_id = r.related_doc
WHERE r.doc_id = 'RG59-4501-F2-D3';

-- Q7. [D10] 증거 연쇄 — 광주 전문의 필드별 생성 주체·검증 상태
SELECT field_path, generated_by, confidence, status
FROM dim_meta WHERE doc_id = 'RG59-3303-F5-D1'
ORDER BY field_path;

-- Q8. [D8] 문서 내용 지리 — 광주 반경 50km 내 지명 언급 문서
--      (PostGIS 가용 시 ST_DWithin, 아니면 bounding-box 근사)
SELECT DISTINCT d.doc_id, d.title_ko, g.place_ko
FROM documents d JOIN dim_geographical g USING (doc_id)
WHERE g.lat BETWEEN 35.16 - 0.45 AND 35.16 + 0.45
  AND g.lon BETWEEN 126.85 - 0.55 AND 126.85 + 0.55;

-- Q9. [하향 매핑 §3.3] Dublin Core 15요소로의 무손실 축약(projection) 예시
SELECT d.doc_id,
       o.sender          AS "dc:creator",
       d.created_date    AS "dc:date",
       d.title_en        AS "dc:title",
       c.keywords        AS "dc:subject",
       'text/telegram'   AS "dc:format"
FROM documents d
LEFT JOIN dim_organizational o USING (doc_id)
LEFT JOIN dim_content c USING (doc_id)
WHERE d.doc_id = 'RG59-3303-F5-D1';

-- Q10. [복합] NLK 기수집분 중 재카탈로깅 미완(단계<5)이며 한국전쟁기인 문서
SELECT d.doc_id, d.title_ko, i.recatalog_stage, d.nlk_ref
FROM documents d
JOIN dim_integration i USING (doc_id)
JOIN dim_context ctx USING (doc_id)
WHERE d.source = 'nlk' AND i.recatalog_stage < 5 AND ctx.period_tag = 'war';
