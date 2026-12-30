"""KARA API v2.1 · 실호출 통합 테스트 (11개 경로 전수)"""
import httpx, sys

BASE = "http://localhost:8000"
c = httpx.Client(base_url=BASE, timeout=10)
results = []

def check(name, cond, detail=""):
    results.append((name, cond, detail))
    print(("✅" if cond else "❌"), name, "—", detail)

# 1. healthz
r = c.get("/healthz");  check("GET /healthz", r.status_code == 200 and r.json()["status"] == "ok", str(r.json()))

# 2. /search 전체
r = c.get("/search", params={"q": "광주"})
j = r.json();  check("GET /search?q=광주", r.status_code == 200 and j["total"] >= 1,
                     f"{j['total']}건, top={j['results'][0]['doc_id'] if j['results'] else None}")

# 3. /search source=nlk 필터
r = c.get("/search", params={"q": "Inchon", "source": "nlk"})
j = r.json();  check("GET /search source=nlk", j["total"] == 1 and j["results"][0]["source"] == "nlk",
                     f"{j['results'][0]['doc_id']} nlk_ref={j['results'][0]['nlk_ref']}")

# 4. /search/semantic
r = c.get("/search/semantic", params={"q": "발포 학살"})
check("GET /search/semantic", r.status_code == 200 and len(r.json()["results"]) >= 1, r.json()["engine"])

# 5. /documents/{id} — 15차원 조인 + 증거 연쇄
r = c.get("/documents/RG59-3303-F5-D1")
j = r.json()
ling = j["dimensions"]["dim_linguistic"]
check("GET /documents/{id} 15차원", float(ling["urgency_score"]) == 0.98 and float(ling["sentiment_shift"]) == -0.78,
      f"urgency={ling['urgency_score']} sentiment={ling['sentiment_shift']} chain={len(j['dimensions']['evidence_chain'])}필드")

# 6. /documents/{id}/pages
r = c.get("/documents/RG59-3303-F5-D1/pages")
check("GET /documents/{id}/pages", r.status_code == 200 and len(r.json()["pages"]) == 2, f"{len(r.json()['pages'])}p TIFF")

# 7. /ai/summarize — 모델 라우팅
r = c.post("/ai/summarize", json={"document_id": "RG59-3303-F5-D1", "model": "gemini-3-1-pro"})
j = r.json();  check("POST /ai/summarize 라우팅", j["route"]["role"] == "translation", f"{j['model']} → {j['route']['note']}")
r2 = c.post("/ai/summarize", json={"document_id": "RG59-3303-F5-D1", "model": "gpt-99"})
check("POST /ai/summarize 미지 모델 422", r2.status_code == 422, str(r2.status_code))

# 8. /ai/ner + 형태소
r = c.post("/ai/ner", json={"document_id": "RG59-3303-F5-D1", "include_morphology": True})
j = r.json();  check("POST /ai/ner", "Kwangju" in j["entities"]["places"] and j["morphology"] is not None,
                     f"places={len(j['entities']['places'])} f1={j['f1_reference']}")

# 9. /ai/analyze, /ai/translate
r = c.post("/ai/analyze", params={"document_id": "RG59-4501-F2-D3"})
check("POST /ai/analyze", float(r.json()["linguistic_dimension"]["lexical_density"]) == 0.62, "트루먼 0.62")
r = c.post("/ai/translate", json={"document_id": "RG59-3303-F5-D1", "target_lang": "en"})
check("POST /ai/translate", "massacre" in r.json()["translation"], "EN 요약 반환")

# 10. /nlk/*
r = c.get("/nlk/collection")
j = r.json();  check("GET /nlk/collection", j["nlk_total_pages"] == 3254748 and len(j["sample_documents"]) == 1,
                     f"총 {j['nlk_total_pages']:,}p, 샘플 {j['sample_documents'][0]['nlk_ref']}")
r = c.get("/nlk/integration-status")
check("GET /nlk/integration-status", "5,358,037" in r.json()["equation"], r.json()["equation"])

# 11. /stats/dashboard + 404 처리
r = c.get("/stats/dashboard")
j = r.json();  check("GET /stats/dashboard", j["targets"]["integrated_2032"] == 5358037,
                     f"docs={j['total_documents']} urgency_top={j['top_urgency'][0]['doc_id']}")
r = c.get("/documents/NO-SUCH-DOC")
check("404 처리", r.status_code == 404, str(r.status_code))

n_pass = sum(1 for _, ok, _ in results if ok)
print(f"\n{'='*50}\n결과: {n_pass}/{len(results)} 통과")
sys.exit(0 if n_pass == len(results) else 1)
