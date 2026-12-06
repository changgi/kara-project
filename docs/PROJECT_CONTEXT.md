# PROJECT_CONTEXT.md — KARA Project 인수인계 문서

> 새 Claude Code 세션이 이 문서 하나로 전체 맥락을 파악하도록 작성됨.
> 최종 갱신: 2026.05.16 · v2.1 완료 시점

---

## 1. 프로젝트가 무엇인가

**KARA Project (Korean Archives Recovery from America)**
미국 NARA에 있는 한국 관련 기록(1882-1990, 500만+ 페이지)을 전수조사·디지털화하여
15차원 메타데이터 + AI 분석으로 재구성하고 시민에게 무료 공개하는 6년 국책 사업 **기획 포트폴리오**.

- 사업 책임자(가상 시나리오의 주인공이자 실제 작성자): **Kyle(카일)**, 국가기록원 기록관리교육센터
- 이 레포는 실제 시스템 코드가 아니라 **사업 기획·제안·홍보·학술 산출물의 통합 저장소**
- 산출물 품질 기준: 정부 제출·학회 발표·방송 제안이 즉시 가능한 수준

## 2. 버전 히스토리

| 버전 | 시점 | 핵심 |
|------|------|------|
| v1.0 | 2026.01-05 | 6단계(Phase 1-6) 67개 산출물: 기획 23문서 → HTML/PPT → DB/제안서/API → 학술/모바일 → 웹사이트 → SNS/다큐 |
| v2.0 | 2026.05.16 | 통합 정리 |
| **v2.1** | **2026.05.16** | **최신 정보 전면 반영. 결정적 발견: NLK 3,254,748 페이지** |

### v2.1의 결정적 전환

웹 검색으로 확인된 사실: **국립중앙도서관(NLK)이 이미 NARA 한국 자료 3,254,748 페이지를
디지털 수집**(2003-2023, USDA·OWI·GHQ·SCAP·UNC·베트남전·북한 압수문서).

이에 따라 사업 서사를 전면 재구성:
- 기존: "500만 페이지를 처음부터 발굴"
- **변경: "NLK 325만 + KARA 신규 200만 = 통합 500만"**
- 핵심 문구: **"NLK가 디지털화한 것을, KARA가 지식화한다"**
- 효과: 중복 투자 우려 해소, 부처 협력(문체부-행안부) 정당화, 11번째 핵심 메시지 "NLK Foundation" 추가
- Q&A 11종으로 확장 (Q3: NLK 중복 투자 질문 대응)

### v2.1에서 갱신된 외부 사실 (출처 포함)

| 사실 | 값 | 출처 |
|------|-----|------|
| NARA 전체 보유 | 130억 페이지, 디지털화 500,406,333 | archives.gov (2026.04.08) |
| NARA FY25 조회수 | 1.29억 회 (+50% YoY) | archives.gov |
| NLK 수집 | 3,254,748 페이지 | nl.go.kr/EN/contents/EN35401000000.do |
| PostgreSQL | 18.4 (2026.05.14 출시, ~2030.11 지원) | postgresql.org |
| Claude Opus 4.7 | 2026.04.16 출시, SWE-bench Pro 64.3% | anthropic |
| GPT-5.5 | 2026.04.23 출시, Terminal-Bench 2.0 82.7%, 1M ctx | openai |
| Gemini 3.1 Pro | GPQA 94.3% | google |
| DeepSeek V4 | $0.14/M tokens | deepseek |
| 국가기록원 동향 | 한-모로코 협력(05.11), 동학농민혁명 복원(05.07) | archives.go.kr |

## 3. v2.1 산출물 전체 목록 (18개 + Master ZIP)

### 문서 (docs/)
1. **ULTIMATE_GUIDE** (23KB) — 10,000+단어 종합 매뉴얼, 8개 사용자 그룹별 가이드
2. **MASTER_DOCUMENT** (17KB) — 사업 기획서: 비전/6대영역/6년계획/예산/조직/리스크
3. **5분발표스크립트** (13KB) — 국회 보고용, 타임코드·호흡 가이드·Q&A 11종
4. **학술논문초록_패키지** (19KB) — 4트랙(한국학/기록학/DH/정보학) × 한/영 = 8초록, 분량 검증 완료
5. **다큐멘터리_시놉시스** (27KB) — 3부작, 41명 인터뷰, 단계 방송(2027 광복 82주년 1+2부 / 2033 88주년 3부)
6. **정부제안서_보완자료** (12KB) — 기존 27p PDF에 첨부하는 10p Executive Summary
7. **한국어형태소분석_가이드** (12KB) — Mecab-ko + khaiii + Claude Opus 4.7 3단 파이프라인, 커스텀 사전, 벤치마크
8. **CHANGELOG** (7KB) — v2.0→v2.1 전체 변경 내역

### 기술 (database/, api/)
9. **docker-compose.yml** — PostgreSQL 18.4 + PostGIS 3.6 + ES 8.16 + Weaviate 1.27 + Redis 7.4 풀스택
10. **Database README** — 실행법 + 실전 쿼리 10종 + 마이그레이션 가이드
11. **kara_openapi_v2.1.yaml** (24KB) — OpenAPI 3.1, 11 paths, NLK 통합 엔드포인트(/nlk/*), Multi-LLM 라우팅 파라미터

### 시각 (assets/)
12. **NLK_Foundation_Infographic.png** (2160×2700) — "우리는 혼자가 아닙니다" 세로형
13. **SNS_Card_09_NLK_Foundation.png** (2160×2160) — 다크 배경 정방형, 카드뉴스 9번
14. **NLK_Integration_Dashboard.html** — 4 KPI + 4단계 진행바 + 7년 타임라인 + RG별 비교
15. **Academic_Poster.png** (1800×2800) — 학회 포스터, 8섹션 2컬럼
16. **Presentation.pptx** (437KB) — 13장, pptxgenjs, 시각 QA 완료

### 배포 (site/, 별도 ZIP)
17. **GitHub_Pages_Site_v2.1** — 기존 사이트 + /v2.1/ 페이지 신설 + 메인 NLK 배너 + 통계 개편(3.25M/2.0M/5M+/6)
18. **SNS_Cards_v2.1.zip** — 기존 8장 + NLK 카드 = 9장

## 4. 확립된 제작 파이프라인 (재사용할 것)

### 시각물 파이프라인
```
HTML/CSS 제작 (디자인 토큰 준수)
→ Playwright headless chromium, device_scale_factor=2
→ body 배경 투명화 후 clip 스크린샷
→ PNG (@2x 해상도)
```

### PPTX 파이프라인
```
scripts/build_pptx.js (pptxgenjs 4.x + react-icons + sharp)
→ NODE_PATH=$(npm root -g) node build_pptx.js
→ soffice --headless --convert-to pdf
→ pdftoppm -jpeg -r 100
→ view로 슬라이드별 시각 검증 → 결함 수정 → 재검증 (1-2 사이클)
```
검증에서 실제로 잡았던 결함 유형: 텍스트 박스 오버플로우(한국어 4줄 정의문), rich-text 중복 add,
브랜드 뱃지 줄바꿈(w 부족), 라벨 겹침. → **텍스트가 박스에 들어가는지 항상 먼저 확인**.

### 렌더 규격
| 용도 | 크기 | 비고 |
|------|------|------|
| 인스타 정방형 | 1080×1080 @2x | SNS 카드 |
| 인스타 포트레이트 | 1080×1350 @2x | 인포그래픽 |
| 학회 포스터 | 900×1400 @2x | 인쇄용 |
| PPTX | LAYOUT_WIDE 13.3×7.5" | 국회 보고 |

## 5. 반복 사용하는 서사 자산

- **3대 사례 문서**: 트루먼-애치슨 통화록(1950.6.24, RG 59), 광주 발포 전문(1980.5.21, Box 3303, "deliberate massacre"), 김대중 IRR 파일(1973)
- **광주 시연 수치**: 검색 0.3초, Claude Opus 4.7 분석 1.7초, 긴급도 0.98, 감성 -0.78, 어휘밀도 0.72, must 5회
- **15차원**: D1 물리(12계층)~D15, 문서당 200+ 질의 필드
- **Tier 분류**: S(RG 59/84/554/338/319, 18K박스) > A(15개) > B(30개) > C(100개)
- **연차 목표**: 2026 3.32M → 2027 3.50M → 2028 4.00M → 2029 4.40M → 2030 4.70M → 2031 4.95M → 2032 5.36M
- **글라이스틴 서사**: 94세, "It's their history. They deserve it. Make it happen — before I go."
- **6개 협력 부처**: 행안부(주관)·문체부(NLK 통합)·외교부(MOU)·교육부(인력)·국가유산청(UNESCO)·국방부(군 기록)

## 6. 미완 백로그 (다음 세션 후보 작업)

우선순위 순:
1. **Live Demo HTML v2.1** — 기존 KARA_Archive_Live_Demo.html에 NLK 통합 검색(소스 필터 nlk/kara/both), Multi-LLM 선택 UI 추가
2. **Mobile UI Mockups v2.1** — 8화면에 "NLK Foundation" 화면 1개 추가 (9화면)
3. **D3.js 인터랙티브 차트** — NLK vs KARA 성장 곡선(2003-2032), 애니메이션
4. **논문 본문 집필** — 초록 4트랙 완료 상태에서 Version B(기록학, 한국기록관리학회지) 본문 우선
5. **v2.2 준비** — NARA MOU/NLK 협약/글라이스틴 인터뷰 결과 반영 구조 설계

## 7. Claude Code 첫 프롬프트 예시

새 세션에서 이렇게 시작하면 된다:

```
이 레포는 KARA Project v2.1 포트폴리오야.
CLAUDE.md와 docs/PROJECT_CONTEXT.md를 읽고 현재 상태를 요약해줘.
그 다음 백로그 1번(Live Demo v2.1)부터 시작하자.
```

— Soli Deo Gloria — · KARA Project v2.1 · 2026.05.16
