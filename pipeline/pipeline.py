#!/usr/bin/env python3
"""
KARA v2.1 · D4/D5 실계산 파이프라인 (논문 §4.1 ③④단계 참조 구현)
==================================================================
임의의 기록 텍스트(영문 전문·한국어 번역층)에서 D4(내용)·D5(언어) 차원
수치를 **실제로 계산**하고, 15차원 스키마 적재 형식(JSON)으로 출력한다.

엔진 구성 (로컬 검증용):
  · 한국어 형태소: Kiwi (kiwipiepy) — 프로덕션 1차 엔진은 Mecab-ko 0.9.2,
    교차검증은 khaiii. 여기서는 환경 제약으로 Kiwi 단일 엔진이며 출력에 명시.
  · 영문 통계: 규칙 기반 (modal 빈도·수동태 근사·어휘밀도)
  · 긴급도: 외교 전문 어휘 가중 사전 (FLASH/IMMEDIATE 체계)
  · 감성: 소형 극성 사전 근사 — 프로덕션(Claude Opus 4.7(2026.06 분석 시점 모델; 현행 Claude 5.6 세대)) 대체가 아니라
    그 입력이 되는 전처리 통계층이다. 모든 출력에 engine 필드로 명시.

사용:
  python3 pipeline.py --file cable.txt --lang en [--doc-id ID --db]
  python3 pipeline.py --text "..." --lang ko

— Soli Deo Gloria — · KARA Project v2.1 · 2026
"""
from __future__ import annotations

import os

import argparse, json, re, sys
from collections import Counter

# ----------------------------------------------------------------- 사전들
MODALS = ["must", "should", "shall", "will", "would", "may", "might", "can", "could"]

URGENCY_LEXICON = {         # 외교 전문 긴급 어휘 가중치
    "flash": 5, "immediate": 4, "urgent": 4, "critical": 3, "niact": 5,
    "priority": 2, "emergency": 4, "massacre": 3, "casualties": 2,
    "fatalities": 2, "deliberate": 2, "highest": 2,
}
NEG_LEXICON = {"massacre", "fire", "fired", "killed", "dead", "fatalities",
               "wounded", "suppression", "die", "casualties", "war", "attack",
               "invasion", "seizing", "crisis"}
POS_LEXICON = {"peace", "agreement", "success", "stable", "calm", "recovery"}

EN_STOP = set("""a an the and or but if then of to in on at by for with from as is are was
were be been being this that these those it its he she they we you i his her their our
not no has have had do does did""".split())

# 커스텀 역사 사전 (데모 발췌 — 프로덕션 1,247항목)
HISTORY_LEXICON_KO = {
    "계엄군": "ORG", "광주": "LOC", "도청": "LOC", "글라이스틴": "PER",
    "전두환": "PER", "트루먼": "PER", "애치슨": "PER", "맥아더": "PER",
    "인천상륙작전": "EVT", "한국전쟁": "EVT", "5·18": "EVT",
    "국무부": "ORG", "미 대사관": "ORG", "유엔군사령부": "ORG",
}


# ----------------------------------------------------------------- 영문 D5
def analyze_en(text: str) -> dict:
    sentences = [s for s in re.split(r"(?<=[.!?])\s+|\n{2,}", text.strip()) if s.strip()]
    words = re.findall(r"[A-Za-z']+", text.lower())
    n_w, n_s = len(words), len(sentences)

    modal_freq = {m: words.count(m) for m in MODALS if words.count(m)}
    # 수동태 근사: be동사 + 과거분사(-ed/-en 휴리스틱)
    passives = re.findall(r"\b(?:is|are|was|were|been|being|be)\s+\w+(?:ed|en)\b", text.lower())
    passive_ratio = round(len(passives) / max(n_s, 1), 3)

    content_words = [w for w in words if w not in EN_STOP and len(w) > 2]
    lexical_density = round(len(set(content_words)) / max(n_w, 1), 2)

    urg_raw = sum(URGENCY_LEXICON.get(w, 0) for w in words)
    urgency = round(min(urg_raw / 18.0, 1.0), 2)          # 18점 포화 정규화

    neg = sum(1 for w in words if w in NEG_LEXICON)
    pos = sum(1 for w in words if w in POS_LEXICON)
    sentiment = round((pos - neg) / max(pos + neg, 1), 2)

    return {
        "engine": "rule-based-en (preprocessing layer; production semantic pass: claude-opus-4-7)",
        "word_count": n_w, "sentence_count": n_s,
        "lexical_density": lexical_density,
        "passive_ratio": passive_ratio,
        "modal_freq": modal_freq,
        "urgency_score": urgency,
        "sentiment_lexical": sentiment,
    }


# ----------------------------------------------------------------- 한국어 D4/D5
def analyze_ko(text: str) -> dict:
    from kiwipiepy import Kiwi                    # 지연 임포트
    kiwi = Kiwi()
    toks = kiwi.tokenize(text)
    tags = Counter(t.tag for t in toks)
    nouns = [t.form for t in toks if t.tag.startswith("NN")]
    verbs = [t.form for t in toks if t.tag.startswith("VV")]
    n = len(toks)

    ents: dict[str, list] = {"PER": [], "LOC": [], "ORG": [], "EVT": []}
    for surface, label in HISTORY_LEXICON_KO.items():
        if surface in text and surface not in ents[label]:
            ents[label].append(surface)

    return {
        "engine": "kiwipiepy (local verification; production: mecab-ko 0.9.2 + khaiii cross-check)",
        "token_count": n,
        "noun_ratio": round(len(nouns) / max(n, 1), 3),
        "top_nouns": [w for w, _ in Counter(nouns).most_common(8)],
        "verb_count": len(verbs),
        "pos_distribution": dict(tags.most_common(6)),
        "entities_lexicon": ents,
        "lexicon_note": "커스텀 역사 사전 데모 발췌(프로덕션 1,247항목) 매칭 결과",
    }


# ----------------------------------------------------------------- DB 적재
def load_to_db(doc_id: str, en: dict | None, ko: dict | None, dsn: str):
    import psycopg2
    conn = psycopg2.connect(dsn); cur = conn.cursor()
    if en:
        cur.execute(
            """INSERT INTO dim_linguistic (doc_id, lexical_density, passive_ratio,
                   urgency_score, modal_freq, morphology)
               VALUES (%s,%s,%s,%s,%s,%s)
               ON CONFLICT (doc_id) DO UPDATE SET
                   lexical_density=EXCLUDED.lexical_density,
                   passive_ratio=EXCLUDED.passive_ratio,
                   urgency_score=EXCLUDED.urgency_score,
                   modal_freq=EXCLUDED.modal_freq,
                   morphology=EXCLUDED.morphology""",
            (doc_id, en["lexical_density"], en["passive_ratio"], en["urgency_score"],
             json.dumps(en["modal_freq"]), json.dumps(ko or {})))
        # 증거 연쇄 기록 (§3.1 원칙 3)
        for fp in ("dim_linguistic.lexical_density", "dim_linguistic.urgency_score"):
            cur.execute(
                """INSERT INTO dim_meta (doc_id, field_path, generated_by, model_ver, confidence, status)
                   VALUES (%s,%s,'pipeline.py:rule-based','v2.1',0.80,'machine')
                   ON CONFLICT (doc_id, field_path) DO UPDATE SET generated_by=EXCLUDED.generated_by""",
                (doc_id, fp))
    conn.commit(); conn.close()


# ----------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text"); ap.add_argument("--file")
    ap.add_argument("--lang", choices=["en", "ko", "both"], default="both")
    ap.add_argument("--doc-id"); ap.add_argument("--db", action="store_true")
    ap.add_argument("--dsn", default=os.getenv("KARA_DSN", "host=localhost dbname=kara user=postgres password=kara_2026_sdg"))  # 로컬 개발 기본값 — 운영에서는 KARA_DSN 환경변수 사용
    a = ap.parse_args()

    text = a.text or (open(a.file, encoding="utf-8").read() if a.file else None)
    if not text:
        ap.error("--text 또는 --file 필요")

    out: dict = {"doc_id": a.doc_id}
    if a.lang in ("en", "both"):
        out["D5_en"] = analyze_en(text)
    if a.lang in ("ko", "both"):
        out["D4_D5_ko"] = analyze_ko(text)
    print(json.dumps(out, ensure_ascii=False, indent=2))

    if a.db and a.doc_id:
        load_to_db(a.doc_id, out.get("D5_en"), out.get("D4_D5_ko"), a.dsn)
        print(f"\n[DB] {a.doc_id} 적재 + 증거 연쇄 기록 완료", file=sys.stderr)


if __name__ == "__main__":
    main()
