# KARA Project · v2.1

> 🔗 **쇼케이스 사이트**: https://kara-project.archives.ai.kr/ · 저장소는 **public** 입니다.

**Korean Archives Recovery from America** — 미국 NARA에 산재한 한국 관련 기록 500만 페이지를
발굴·디지털화·지식화·공개하는 6년(2026–2032) 국책 사업의 포트폴리오 저장소.

> **"NLK가 디지털화한 것을, KARA가 지식화한다."**
> 국립중앙도서관(NLK) 3,254,748 페이지 + KARA 신규 2,000,000+ = **통합 5,000,000+ 페이지** (최종 5,358,037)

![Live Demo 시연](assets/live_demo_시연.gif)

*실제 데모를 헤드리스 브라우저로 구동해 녹화한 22초: 전체 12건 검색 → NLK 소스 필터 → "광주" 정밀검색 → 광주 5·18 발포 전문 → 15차원 분석 패널 → Gemini 3.1 Pro 한국어 AI 요약. 원본 MP4: `assets/live_demo_시연영상.mp4`*

---

## 이 저장소가 다른 기획서 저장소와 다른 점

문서가 주장하는 수치를 **코드가 재실행으로 증명**합니다. 아래 성적은 전부 이 저장소 안에서 다시 돌려볼 수 있습니다.

| 층 | 위치 | 검증 성적 |
|-----|------|----------|
| 15차원 DB 스키마 | `database/schema/` | PostgreSQL 실증 — 검증 쿼리 **10/10** |
| FastAPI 참조 구현 | `api/reference_impl/` | 서버 실기동 — 실호출 **15/15** |
| D4/D5 실계산 파이프라인 | `pipeline/` | 광주 전문 E2E — 계산→적재→증거연쇄 |
| 10만 건 성능 벤치마크 | `bench/` | **5/5 쿼리 p95 < 100ms** (254ms 위반 발견 → GiST+KNN으로 **17배** 개선) |
| 불변 수치 게이트 | `scripts/check_invariants.py` | 전 산출물 **FAIL 0** (5회 실전 가동, 결함 1건 적발 이력) |
| 테스트 스위트 | `tests/` | pytest **29/29** (게이트의 게이트 포함) |
| CI | `.github/workflows/ci.yml` | push마다 게이트→스키마→pytest 자동 |
| 접근성 | `docs/A11Y_REPORT.md` | axe-core serious **148 → 0** |

## 저장소 구조

```
kara-project/
├── CLAUDE.md          Claude Code 작업 지침 (불변 수치·작업 규칙)
├── docs/              기획·논문(국/영)·제안서·발표 스크립트·v2.2 계획 + GitHub Pages 게시본 (index.html·en/·archive/…)
│   ├── PROJECT_CONTEXT.md   ★ 전체 인수인계 — 가장 먼저 읽기
│   └── MAKING_OF.md         AI와 115턴으로 만든 제작과정 기록
├── database/          docker-compose + 15차원 스키마 SQL
├── api/               OpenAPI 3.1 명세 + FastAPI 참조 구현
├── pipeline/          형태소·D5 실계산 모듈 (Kiwi/규칙 기반)
├── bench/             합성 10만 건 생성 SQL + 벤치마크 + 보고서
├── tests/             pytest 29항목 (게이트·파이프라인·API)
├── scripts/           품질 게이트 등 자동화
├── site/              정적 사이트 작업본 (게시본은 docs/)
└── assets/            Live Demo·모바일 목업·성장 곡선·SNS 카드·시연 영상
```

## 빠르게 돌려보기

```bash
# ① 인터랙티브 데모 (설치 불필요)
open assets/live_demo.html

# ② DB + 시드 + 검증 (PostgreSQL 필요)
createdb kara
psql -d kara -f database/schema/01_schema.sql -f database/schema/02_seed.sql
psql -d kara -f database/schema/03_verify.sql     # 10/10 확인

# ③ API 서버 + 테스트
pip install -r requirements-dev.txt
uvicorn api.reference_impl.main:app --port 8000
python3 -m pytest tests/                           # 29/29

# ④ 품질 게이트 (산출물 수정 후 필수)
python3 scripts/check_invariants.py .              # FAIL 0 확인

# ⑤ 성능 벤치마크 (합성 10만 건, 약 2초 생성)
createdb kara_bench && psql -d kara_bench -f database/schema/01_schema.sql -f bench/bench_seed.sql
python3 bench/bench_run.py
```

## 핵심 수치 (절대 변경 금지 — `CLAUDE.md` Invariants)

NLK 수집 **3,254,748** 페이지(2023년 말 공표 기준, 최신 공표 확인 중) · KARA 신규 **2,000,000+** · 통합 최종 **5,358,037** ·
사업 6년(2026.06–2032.05) · ₩4,200,000,000 · 25명 · RG 150+ · 박스 20,000 · 시기 1882–1990 ·
F1 인물 0.94 / 장소 0.91 / 사건 0.88

## 문서 안내

- 기획 전체: `docs/MASTER_DOCUMENT.md` · 종합 가이드: `docs/ULTIMATE_GUIDE.md`
- 학술: `docs/논문본문_기록학트랙.md`(국문) · `docs/Paper_Body_EN.md`(American Archivist 투고용) · `docs/투고패키지_커버레터.md`
- 발표: `assets/presentation.pptx`(14장) · `docs/발표스크립트_5분.md`(선택 브릿지·Q&A 12종)
- 다음 버전: `docs/V2.2_PLAN.md` — 트리거(NLK 협약·NARA MOU·글라이스틴 인터뷰) 기반
- 변경 이력: `docs/CHANGELOG.md`

## 보안

- `database/docker-compose.yml`의 DB 비밀번호 기본값은 `<REDACTED_POSTGRES_PASSWORD>` / `<REDACTED_PGADMIN_PASSWORD>`
  자리표시자이며, 실제 값은 `database/.env.example`을 복사한 `.env`에서 지정합니다.
- 로컬 개발·테스트 편의를 위해 파이썬 모듈에는 로컬 전용 기본값(`kara_2026_sdg`)이 들어 있고,
  `KARA_DSN` 환경변수가 항상 우선합니다 — 운영·외부 노출 환경에서는 반드시 `KARA_DSN`으로 교체하세요.
  CI의 PostgreSQL 서비스 컨테이너는 실행마다 다른 비밀번호(`kara_ci_<run_id>`)를 씁니다.
- `.env`, `private/`, 키 파일(`*.pem`, `*.key`)은 `.gitignore`로 제외됩니다.
- 문서의 이메일 주소(`kara.project@archives.go.kr` 등)는 **예시용 주소**입니다.

## 크레딧

**Song Chang-gi (Kyle · 카일)** · 국가기록원 · chgsong@naver.com · [github.com/changgi](https://github.com/changgi) · @카일의_AI_기록관리

문서 CC BY 4.0 · 코드 MIT

> *"기록은 기억의 어머니이며, 기억은 미래의 아버지이다."*

— Soli Deo Gloria — · v2.1 Final · 2026.12
