# CLAUDE.md — KARA Project

> **Korean Archives Recovery from America** · v2.1 (2026.05.16)
> 미국 NARA 한국 관련 기록 500만 페이지 발굴·디지털화·공개 국책 사업의 산출물 저장소.
> 이 파일은 Claude Code가 이 레포에서 작업할 때 반드시 따라야 하는 지침이다.

---

## 프로젝트 한 줄 요약

**"NLK가 디지털화한 것을, KARA가 지식화한다."**
국립중앙도서관(NLK)이 20년간 수집한 NARA 한국 자료 **3,254,748 페이지**를 기반으로,
KARA가 **200만 페이지를 신규 발굴**하고, 통합 **500만+ 페이지**를 **15차원 메타데이터**로
재구성하여 웹·모바일·API로 시민에게 무료 공개하는 **6년(2026-2032) · 42억원 · 25명** 사업.

## 절대 변경 금지 (Invariants)

이 수치·문구는 모든 산출물에서 일관되게 유지한다. 수정 시 반드시 사용자 확인:

| 항목 | 값 |
|------|-----|
| NLK 수집량 | **3,254,748 페이지** (2023년 말 기준) |
| KARA 신규 목표 | 2,000,000+ 페이지 |
| 통합 목표 | 5,000,000+ (최종 5,358,037) |
| NARA 전체 | 약 135억 페이지 (2026.04.08 기준) |
| 사업 기간·예산·인력 | 6년(2026.06-2032.05) · ₩4,200,000,000 · 25명 |
| Record Groups / 박스 | 150+ / 20,000 |
| 시기 범위 | 1882-1990 (108년) |
| 핵심 인용구 | "기록은 기억의 어머니이며, 기억은 미래의 아버지이다." |
| 모토 | **Soli Deo Gloria** (모든 산출물 하단에 표기) |
| 사업 책임자 | Kyle (카일) · 국가기록원 기록관리교육센터 |
| SNS | @카일의_AI_기록관리 |
| F1 점수 | 인물 0.94 · 장소 0.91 · 사건 0.88 |
| 광주 전문 | RG 59, Box 3303, Folder 5, Doc 1 · 긴급도 0.98 · 감성 -0.78 · 어휘밀도 0.72 |
| 글라이스틴 | 94세, 2026.10까지 인터뷰 시급 |

## 디자인 토큰 (모든 시각 산출물 공통)

```css
--brand-primary:   #8B1A1A;   /* Berry Red — 메인 */
--brand-secondary: #1E3A5F;   /* Navy — NLK/보조 */
--brand-accent:    #B8860B;   /* Antique Gold — 강조 */
--brand-ink:       #1A1612;   /* Deep Ink — 다크 배경 */
--surface-base:    #FAF7F2;   /* Warm Off-white — 배경 */
--surface-paper:   #F5F0E6;   /* Cream Paper */
--line:            #D4C8B0;
--line-light:      #E8DFCA;
```

- 폰트: **Cormorant Garamond**(영문 디스플레이) + **Noto Sans/Serif KR**(본문) + **JetBrains Mono/Consolas**(모노)
- PPTX 헤더 폰트는 Georgia (환경 호환)
- 색상 역할 규칙: NLK 관련 = Navy, KARA 신규 = Berry Red, 통합/강조 = Gold
- 다크 슬라이드/섹션 배경 = #1A1612, 상단 스트라이프 Berry + 하단 Gold
- pptxgenjs에서 hex에 `#` 절대 금지 (파일 손상)

## 기술 스택 (v2.1 확정, 2026.05 기준)

| 레이어 | 선택 | 이유 |
|--------|------|------|
| RDBMS | PostgreSQL **18.x** | 2030년까지 5년 지원. 16 아님! |
| GIS | PostGIS 3.6 | |
| 검색 | Elasticsearch 8.16 + **Mecab-ko** | 한국어 형태소 |
| 벡터 | Weaviate 1.27 | |
| AI 메인 | **Claude Opus 4.7(2026.06 분석 시점 모델; 현행 Claude 5.6 세대)** (claude-opus-4-7) | SWE-bench Pro 64.3% |
| AI 보조 | GPT-5.5 · Gemini 3.1 Pro(번역) · Sonnet 4.6(대량) · DeepSeek V4(저비용) | Multi-LLM routing |
| 백엔드 | FastAPI 0.115 / Python 3.13 / Node 22 LTS | |
| 프론트 | Next.js 15 (React 19) / React Native 0.77 | |
| 문서 생성 | pptxgenjs 4.x + react-icons + sharp / Playwright(@2x PNG 렌더) | |

## 레포 구조

```
kara-project/
├── CLAUDE.md              ← 이 파일
├── docs/                  ← 모든 v2.1 문서 (md)
│   ├── PROJECT_CONTEXT.md ← ★ 전체 인수인계 컨텍스트 (가장 먼저 읽기)
│   ├── ULTIMATE_GUIDE.md
│   ├── MASTER_DOCUMENT.md
│   ├── CHANGELOG.md
│   └── ...
├── database/              ← docker-compose + schema/ (15차원 SQL, 10/10 검증)
├── api/                   ← openapi.yaml + reference_impl/ (FastAPI, 15/15 검증)
├── pipeline/              ← D4/D5 실계산 모듈 (E2E 검증)
├── site/                  ← GitHub Pages 사이트 (index + /v2.1/ 페이지)
├── assets/                ← 인포그래픽·포스터·SNS 카드 PNG
├── scripts/               ← build_pptx.js 등 생성 스크립트
└── .claude/settings.json  ← 권한 설정
```

## 작업 규칙

1. **새 세션 시작 시**: `docs/PROJECT_CONTEXT.md`를 먼저 읽고 현재 상태 파악.
2. **문서 갱신**: 기존 v2.1 문서를 수정할 땐 위 Invariants 표와 대조. 버전 올릴 땐(v2.2) CHANGELOG에 기록.
3. **시각 산출물**: HTML로 제작 → Playwright device_scale_factor=2로 PNG 렌더가 기본 파이프라인. 인스타 정방형 1080×1080, 포트레이트 1080×1350, 포스터 900×1400.
4. **PPTX**: `scripts/build_pptx.js` 수정 → `NODE_PATH=$(npm root -g) node build_pptx.js` → soffice로 PDF 변환 → pdftoppm으로 JPG → 시각 검증 루프. 텍스트 오버플로우가 가장 흔한 결함.
5. **한국어 우선**: 산출물 본문은 한국어, 학술 초록은 한/영 병기.
6. **모든 산출물 하단**: "— Soli Deo Gloria —" + 버전 + 날짜 + @카일의_AI_기록관리.
7. **커밋 메시지**: 한국어, `[영역] 요약` 형식 (예: `[docs] 정부제안서 v2.2 예산표 갱신`).
8. **품질 게이트**: 산출물을 수정·추가한 턴의 끝에는 반드시 `python3 scripts/check_invariants.py .` 를 실행해 FAIL 0을 확인한다. 코드 수정 시에는 `python3 -m pytest tests/` (28항목)도 함께. GitHub에 올리면 .github/workflows/ci.yml이 push마다 둘 다 자동 실행한다. 거짓 양성이 나오면 문서가 아니라 게이트 규칙을 고치고 그 이력을 00_QA/README(마스터) 주석에 남긴다.

## Windows 환경 주의 (사용자 로컬)

- Windows 11, 사용자 경로에 공백 존재("Windows11 K") → 훅/스크립트에서 경로는 항상 따옴표로 감싸기
- PowerShell 인코딩: 한국어 파일명 다룰 때 `chcp 65001` 또는 UTF-8 강제
- npm 글로벌 경로 이슈 시 `npm root -g`로 NODE_PATH 명시

## 백로그 현황 (2026.12 기준)

### 완료 (기술 루프 라운드, 2026.12 후반)
- [x] 투고 패키지 (docs/투고패키지_커버레터.md)
- [x] 15차원 스키마 실구현 (database/schema/ — PG16 검증 10/10)
- [x] FastAPI 참조 구현 (api/reference_impl/ — 실호출 15/15)
- [x] D4/D5 실계산 파이프라인 (pipeline/ — E2E 검증)
- [x] 품질 게이트 (scripts/check_invariants.py — 산출물 수정 후 반드시 실행)

### 완료 (v2.1 Final)
- [x] Live Demo v2.1 (assets/live_demo.html) — NLK 소스 필터 + Multi-LLM 셀렉터
- [x] Mobile UI Mockups v2.1 (assets/mobile_mockups.html) — SCREEN 09 NLK Foundation
- [x] D3.js 성장 곡선 (assets/growth_chart.html) — 시리즈 팔레트 #4178B5/#C24444/#B8860B (색각 검증 통과; 브랜드 원색은 UI 전용)
- [x] 논문 본문 기록학 트랙 (docs/논문본문_기록학트랙.md) — 국내 선행연구 5건 원문 대조 반영
- [x] v2.2 계획 수립 (docs/V2.2_PLAN.md) — 트리거 기반 갱신 로드맵

### 대기 (트리거 발생 시 — docs/V2.2_PLAN.md 참조)
- [ ] T1 글라이스틴 인터뷰 결과 반영 (성사/불발 분기 설계 완료)
- [ ] T2 NLK 공식 협약 → v2.2 발행 (단독 성립 시에도 발행)
- [ ] T3 NARA MOU → 리스크 표·NAID 연계 갱신
- [x] 논문 영문 본문 (docs/Paper_Body_EN.md) — American Archivist 투고용 약 3,200단어

### 완료 (공개 준비 라운드, 2026.12 말)
- [x] 접근성 교정 (docs/A11Y_REPORT.md — serious 148→0)
- [x] 제작과정 백서 (docs/MAKING_OF.md) + SNS 카드 10
- [x] 발표 덱 14장(S13 기술 검증) + 스크립트 브릿지·Q12
- [x] 시연 영상 3종 (16:9 녹화 · GIF · 9:16 릴스)
- [x] README 현행화(관문 문서) + 사이트 검증 섹션(국/영)
- [x] Drive 백업·픽시티 검증 + 세션 원문 115턴 복원

### v2.2 발행 시 필수 체크
- NLK 3,254,748 수치를 nl.go.kr에서 재확인 (2024–2026 추가 수집분 가능)
- AI 모델·PostgreSQL 버전 웹 재검증
- 불변 수치 정합 스크립트 통과 후 Master ZIP 재패키징 + 태그 `v2.2`

— Soli Deo Gloria — · v2.1 Final · 2026.12 · @카일의_AI_기록관리
