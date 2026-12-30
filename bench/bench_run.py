#!/usr/bin/env python3
"""
KARA v2.1 · 질의 성능 벤치마크 (논문 §3.4 'sub-100ms' 주장 실측)
대상: 10만 건 합성 코퍼스 · 각 쿼리 30회 (워밍업 3회 제외) · p50/p95/max ms
조건: 웜 캐시, 단일 세션, 로컬 PG 16.16 — 프로덕션(PG 18.x, 읽기복제)과 다름을 명시
"""
import os
import statistics as st
import time
import psycopg2

DSN = os.getenv("KARA_BENCH_DSN", "host=localhost dbname=kara_bench user=postgres password=kara_2026_sdg")  # 로컬 개발 기본값
N, WARM = 30, 3

QUERIES = {
    "Q1 JSONB containment (GIN) — 광주 언급 문서": """
        SELECT count(*) FROM dim_content
        WHERE entities @> '{"places": ["Kwangju"]}'::jsonb""",
    "Q2 trigram 유사 제목 검색 상위 20": """
        SELECT doc_id FROM documents
        WHERE title_en % 'Synthetic Cable No. 4213'
        ORDER BY similarity(title_en, 'Synthetic Cable No. 4213') DESC LIMIT 20""",
    "Q3 복합 다차원 (source+RG+기간+긴급도 조인 정렬)": """
        SELECT d.doc_id, l.urgency_score
        FROM documents d JOIN dim_linguistic l USING (doc_id)
        WHERE d.source = 'nlk' AND d.rg = 'RG 554'
          AND d.created_date BETWEEN '1950-01-01' AND '1953-12-31'
          AND l.urgency_score >= 0.90
        ORDER BY l.urgency_score DESC LIMIT 20""",
    "Q4 JSONB 수치 필터 (modal must>=5) + 집계": """
        SELECT count(*), avg(lexical_density) FROM dim_linguistic
        WHERE (modal_freq->>'must')::int >= 5""",
    "Q5 구체화 뷰 (통합 현황)": """
        SELECT * FROM mv_integration_status""",
}

conn = psycopg2.connect(DSN)
conn.autocommit = True
cur = conn.cursor()

print(f"KARA Query Benchmark · corpus=100,000 docs · n={N} (warm-up {WARM} 제외)")
print("=" * 78)
print(f"{'쿼리':44} {'p50':>7} {'p95':>7} {'max':>7}  판정")
print("-" * 78)

report = []
for name, sql in QUERIES.items():
    times = []
    for i in range(N + WARM):
        t0 = time.perf_counter()
        cur.execute(sql)
        cur.fetchall()
        dt = (time.perf_counter() - t0) * 1000
        if i >= WARM:
            times.append(dt)
    p50 = st.median(times)
    p95 = sorted(times)[int(len(times) * 0.95) - 1]
    mx = max(times)
    verdict = "✅ <100ms" if p95 < 100 else "❌ 초과"
    print(f"{name[:44]:44} {p50:6.1f} {p95:6.1f} {mx:6.1f}  {verdict}")
    report.append((name, p50, p95, mx, p95 < 100))

print("-" * 78)
ok = sum(1 for *_, v in report if v)
print(f"판정: {ok}/{len(report)} 쿼리가 p95 < 100ms")

# 인덱스 사용 확인 (Q1)
cur.execute("EXPLAIN (FORMAT TEXT) " + QUERIES["Q1 JSONB containment (GIN) — 광주 언급 문서"])
plan = "\n".join(r[0] for r in cur.fetchall())
print("\n[Q1 실행계획 발췌]")
print("\n".join(plan.splitlines()[:4]))
conn.close()
