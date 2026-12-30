# 🏛️ KARA Project · Ultimate Portfolio v2.1

> **Korean Archives Recovery from America**
> The Complete Portfolio · 모든 산출물 통합 가이드
> **Updated: 2026년 5월 16일 · 최신 NARA·기술 정보 반영**

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║              K · A · R · A   PROJECT                         ║
║       Korean Archives Recovery from America                  ║
║                                                               ║
║   "흩어진 기억을 모아, 잃어버린 역사를 되찾다."             ║
║                                                               ║
║   ULTIMATE PORTFOLIO v2.1 · 2026.05.16                        ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

---

## 📰 v2.1 주요 업데이트 사항 (2026.05.16)

### 🆕 외부 환경 변화 반영
- **NARA 통계 갱신** (2026.04.08 기준)
  - 전체 보관 자료: 약 135억 페이지 (8,498 cubic feet 신규 등록 / FY2024)
  - 디지털화 완료: 500,406,333 페이지
  - 전자 기록: 33억+ 건 (1 petabyte)
- **국립중앙도서관 NARA 수집 현황** (2023년 말 기준)
  - 누적: **3,254,748 페이지** 한국 관련 자료 디지털 수집
  - USDA, FAS, FEA, OWI, USAFAS, GHQ, SCAP, UNC 자료
- **국가기록원 2026년 동향**
  - 한-모로코 기록관리 협력 (2026.05.11)
  - 동학농민혁명 기록물 복원 (2026.05.07)
  - 외국인 선교사 「조선 기행 편지」 공개 (2026.04.06)
  - 제48차 세계유산위원회 협력 (2026.02.27)

### 🆕 기술 스택 최신화
- **PostgreSQL 16 → 18.x** (2026.05.14 릴리즈)
- **PostGIS 3.4 → 3.6**
- **Claude Sonnet → Claude Opus 4.7(2026.06 분석 시점 모델; 현행 Claude 5.6 세대)** (2026.04.16 출시)
- **GPT-5 → GPT-5.5 / GPT-5.5 Pro** (2026.04.23 출시)
- **Gemini 1.5 → Gemini 3.1 Pro**
- **추가 AI**: Claude Sonnet 4.6, Haiku 4.5, DeepSeek V4

### 🆕 컨텍스트 윈도우 향상
- Claude Opus 4.7: 200K 토큰
- GPT-5.5: 1M 토큰 (long-context BFS 73.7% @ 256K)
- 모두 multimodal (텍스트·이미지·음성·영상)

---

## 🌟 무엇이 들어있나

KARA Project의 **모든 산출물**이 하나의 ZIP에 담겼습니다. 기획부터 정부 제안서, 작동 데모, 웹사이트, SNS 카드, 다큐멘터리 시놉시스까지.

| 통계 | 수치 |
|------|------|
| **총 파일 수** | 67개+ |
| **총 용량** | ~23 MB |
| **개발 기간** | 2026년 1월 - 5월 (5개월) |
| **포함 형식** | MD, HTML, PDF, PPTX, XLSX, SQL, YAML, PNG, JS, CSS |
| **버전** | v2.1 (2026.05.16 업데이트) |

---

## 📂 전체 디렉토리 구조

```
KARA_Ultimate/
│
├── 📜 00_ULTIMATE_GUIDE.md            ← 이 파일 (v2.1, 최신 정보)
├── 📜 README.md                       ← 빠른 안내
├── 📜 CHANGELOG.md                    ← v2.0 → v2.1 변경사항
│
├── 📁 01_Planning/                    [Phase 1: 기획·분석]
│   ├── Master/                        ─ 마스터 기획 문서
│   ├── NARA_Analysis/                 ─ NARA 상세 분석
│   └── Tracking_Sheets/               ─ Excel 추적 시트
│
├── 📁 02_Visualization/               [Phase 2: 시각화]
│   ├── KARA_Project_Portfolio.html
│   ├── KARA_Project_Presentation.pptx
│   └── KARA_Archive_Live_Demo.html
│
├── 📁 03_Implementation/              [Phase 3: 구현]
│   ├── Database/                      ─ PostgreSQL 18.x + PostGIS 3.6
│   ├── Government_Proposal/           ─ 27p 정부 제안서 PDF
│   └── API/                           ─ OpenAPI 3.0 + 개발자 포털
│
├── 📁 04_Outreach/                    [Phase 4: 확산·활용]
│   ├── KARA_학술논문초록_패키지.md     ─ 4트랙 학술 초록
│   └── KARA_Mobile_UI_Mockups.html    ─ 8화면 모바일 UI
│
├── 📁 05_Website/                     [Phase 5: 웹사이트]
│   └── ... (9개 페이지 + assets)
│
└── 📁 06_Distribution/                [Phase 6: 확산 자료]
    ├── SNS_Cards/                     ─ Instagram 8장 PNG
    └── Presentations/                 ─ 5분 발표 + 다큐 시놉시스
```

---

# 🆕 v2.1 최신 정보 상세

## NARA 최신 통계 (2026.04.08 기준)

```
┌────────────────────────────────────────────────────────┐
│              NARA BY THE NUMBERS · 2026                │
├────────────────────────────────────────────────────────┤
│  Locations:              40 facilities                  │
│  Staff:                  2,384                          │
│  Permanent Holdings:     13.5 billion pages             │
│  Artifacts:              725,000+                       │
│  Film:                   450 million feet (85,302 mi)   │
│  Photographs:            41 million                     │
│  Aerial Images:          40 million                     │
│  Maps & Drawings:        10 million                     │
│  Electronic Records:     33 billion (1 PB)              │
│  Digitized in Catalog:   500,406,333 pages              │
│  DPLA Images:            18.7 million                   │
│  Wiki Views:             9.9 billion                    │
│  FY24 Catalog Views:     86 million                     │
│  FY25 Catalog Views:     129 million                    │
│  Budget (FY22 enacted):  $695 million                   │
└────────────────────────────────────────────────────────┘
```

**KARA Project의 의미**: NARA 전체 약 135억 페이지 중 한국 관련 500만 페이지(0.04%)에 집중. **세계 최초의 국가 단위 해외 기록 전수조사**.

## 국립중앙도서관 NARA 수집 현황 (2023년 말 기준)

기존에 알려지지 않은 중요한 사실: 한국 국립중앙도서관(NLK)이 이미 **NARA 한국 관련 자료 3,254,748 페이지**를 디지털 수집했습니다.

### 수집 범위
- USDA (미국 농무부), FAS (외국 농업 서비스), FEA (전시 경제국) 등 민간 부문
- OWI (전쟁정보국), 미 공군 본부, GHQ 극동사령부, SCAP, UNC 등 일제강점기 ~ 한국전쟁 전후
- 베트남전 한국군 파병 관련 자료 (SEA 군 문서)
- 한국전쟁 중 압수한 북한 문서

### KARA Project와의 관계
**KARA Project는 NLK 수집을 보완·확장하는 다음 단계**:
- NLK: 디지털 이미지 + 일부 카탈로그 DB (3.25M 페이지)
- KARA: 15차원 메타데이터 + AI 분석 + 200+ 필드 (5M+ 페이지 목표)
- 협력: NLK 수집본을 KARA 시스템에 통합 가능 (1단계 협업)

## 최신 기술 스택 (2026.05 기준)

### 데이터베이스
- **PostgreSQL 18.x** (2026.05.14 출시) — 메인 RDBMS
  - PostgreSQL 14는 2026.11.12 EOL 예정
  - 18.x 시리즈 5년 지원 (2030년까지)
- **PostGIS 3.6** — 지리 정보 (한반도 GIS)
- **Elasticsearch 8.16** — 전문 검색 (한국어 형태소)
- **Weaviate 1.27** — 벡터 검색

### AI 모델 (KARA에서 활용)
- **Claude Opus 4.7** (2026.04.16) — 메인 분석 엔진
  - SWE-bench Pro 64.3% (최고)
  - Vision 3.75MP, 200K context
  - 한국어 자연스러움 1위
- **GPT-5.5 / GPT-5.5 Pro** (2026.04.23) — 보조 분석
  - Terminal-Bench 2.0 82.7% (최고)
  - 1M context window
  - Native omnimodal (text/image/audio/video)
- **Gemini 3.1 Pro** — 다국어 번역
  - GPQA Diamond 94.3%
  - Google Workspace 통합
- **Claude Sonnet 4.6** — 비용 효율적 처리
- **DeepSeek V4** — 대량 백그라운드 처리 ($0.14/M tokens)
- **Mecab-ko / khaiii** — 한국어 형태소 분석

### 백엔드
- **FastAPI 0.115** (Python 3.13)
- **Node.js 22 LTS**
- **Redis 7.4**

### 프론트엔드
- **Next.js 15** — 웹 플랫폼 (React 19)
- **React Native 0.77** — 모바일 앱
- **D3.js v7.9 / Mapbox GL v3.10** — 시각화
- **Tailwind CSS v4** — 스타일링

### 인프라
- **Kubernetes 1.32** — 컨테이너 오케스트레이션
- **AWS S3 + Glacier** — 디지털 보존
- **CloudFront** — CDN

---

# 🎯 누구를 위한 자료인가?

KARA Ultimate v2.1은 **8가지 사용자 그룹**을 위해 설계되었습니다.

## 🎓 1. 학자 (Researchers)

### 가장 먼저 볼 파일
1. `04_Outreach/KARA_학술논문초록_패키지.md` — 4개 학술지 트랙
2. `02_Visualization/KARA_Project_Portfolio.html` — 비전 종합
3. `01_Planning/NARA_Analysis/NARA_초정밀_다차원_분석_프레임워크.md` — 15차원 메타데이터

### v2.1 추가 활용 시나리오
- NLK가 이미 수집한 3.25M 페이지를 인용 (선행 연구로)
- KARA Project를 NLK 후속 사업으로 위치 설정
- "Computational Hermeneutics with Claude Opus 4.7" 키워드 추가

### 추천 학술지 (2026 기준)
- *The Journal of Korean Studies* (Brill/SSCI)
- *American Archivist* (SAA/SSCI)
- *Digital Scholarship in the Humanities* (Oxford UP/A&HCI)
- *International Journal on Digital Libraries* (Springer/SCIE)
- *한국기록관리학회지* (KCI)

---

## 💼 2. 정부 의사결정자 (Government)

### 가장 먼저 볼 파일
1. `03_Implementation/Government_Proposal/KARA_정부제안서.pdf` — 27p 공식 제안서
2. `06_Distribution/Presentations/KARA_5분발표스크립트.md` — 5분 보고용
3. `02_Visualization/KARA_Project_Presentation.pptx` — 13장 PPT

### v2.1 추가 강조 포인트
- **국가기록원 2026년 활동과의 시너지**
  - 한-모로코 협력 모델 적용 가능
  - 동학농민혁명 기록 복원 노하우 활용
  - 세계유산위원회 등재 확장 가능
- **NLK 3.25M 페이지 기반 위에서의 확장**
- **국제 기록관리 표준 ISAD(G), Dublin Core, EAD 호환**

### 제출 가능 기관
- 행정안전부 국가기록원
- 문화체육관광부 (한국학 정책국)
- 외교부 (한미 양자관계과)
- 한국연구재단
- 한국학중앙연구원
- 동북아역사재단

---

## 👨‍💻 3. 개발자 (Developers)

### 가장 먼저 볼 파일
1. `03_Implementation/Database/README.md`
2. `03_Implementation/API/kara_openapi.yaml`
3. `05_Website/` — GitHub Pages 사이트

### v2.1 업데이트된 실행 명령
```bash
# Database 즉시 실행 (PostgreSQL 18.x + PostGIS 3.6)
cd 03_Implementation/Database
docker compose up -d
# (docker-compose.yml에서 postgres:18.x-alpine 사용)

# AI 분석 (Claude Opus 4.7)
export ANTHROPIC_API_KEY="sk-ant-..."
python ai_analyze.py --model claude-opus-4-7

# 또는 GPT-5.5
export OPENAI_API_KEY="sk-..."
python ai_analyze.py --model gpt-5.5
```

### 기술 스택 매트릭스 (2026.05 기준)
| 레이어 | 기술 | 버전 | 출시일 |
|--------|------|------|--------|
| DB | PostgreSQL | 18.x | 2026.05.14 |
| GIS | PostGIS | 3.6 | 2026.03 |
| Search | Elasticsearch | 8.16 | 2026.04 |
| Vector | Weaviate | 1.27 | 2026.05 |
| API | FastAPI | 0.115 | 2026.03 |
| AI Pri | Claude Opus 4.7 | 4.7 | 2026.04.16 |
| AI Sec | GPT-5.5 | 5.5 | 2026.04.23 |
| Web | Next.js | 15 | 2025.10 |
| Mobile | React Native | 0.77 | 2026.01 |

---

## 🎨 4. 디자이너 (Designers)

### 가장 먼저 볼 파일
1. `04_Outreach/KARA_Mobile_UI_Mockups.html`
2. `05_Website/assets/css/main.css`
3. `06_Distribution/SNS_Cards/`

### 디자인 토큰 (변경 없음 - 안정성 유지)
```css
/* Colors */
--brand-primary:   #8B1A1A   /* Berry Red */
--brand-secondary: #1E3A5F   /* Navy Blue */
--brand-accent:    #B8860B   /* Antique Gold */
--brand-ink:       #1A1612   /* Deep Ink */
--surface-base:    #FAF7F2   /* Warm Off-white */
--surface-paper:   #F5F0E6   /* Cream Paper */
```

---

## 🎤 5. 발표자 (Speakers)

### 가장 먼저 볼 파일
1. `06_Distribution/Presentations/KARA_5분발표스크립트.md`
2. `02_Visualization/KARA_Project_Presentation.pptx`
3. `02_Visualization/KARA_Archive_Live_Demo.html`

### v2.1 발표 시 추가 강조 사항
- "**NLK가 이미 325만 페이지를 수집했지만**, 단순 디지털화에서 멈췄습니다."
- "**KARA Project는 그 위에 15차원 메타데이터와 Claude Opus 4.7 분석을 더합니다**."
- "**500만 페이지 전체를 시민의 손바닥 안에**."

---

## 📱 6. SNS 운영자 (SNS Operators)

### 가장 먼저 볼 파일
1. `06_Distribution/SNS_Cards/KARA_SNS_Card_01.png` ~ `_08.png`
2. `05_Website/index.html`

### v2.1 추천 해시태그
```
#KARAProject #한국근현대사 #NARA #국가기록원
#디지털아카이브 #SoliDeoGloria #카일의AI기록관리
#국립중앙도서관 #ClaudeOpus #ArchivalScience
```

---

## 🎬 7. 방송 PD/감독 (Broadcast)

### 가장 먼저 볼 파일
1. `06_Distribution/Presentations/KARA_다큐멘터리_시놉시스.md`
2. `02_Visualization/KARA_Archive_Live_Demo.html`

### v2.1 다큐멘터리 추가 인터뷰 대상
- **국립중앙도서관 해외기록담당관** (NLK 3.25M 수집 이야기)
- **국가기록원 한-모로코 협력 담당자** (국제 협력 모델)
- **글라이스틴 전 주한 미국 대사** (94세, 마지막 인터뷰 가능성)
- **AI 엔지니어** (Claude Opus 4.7 분석 시연)

---

## 🌐 8. 시민/일반인 (General Public)

### 가장 먼저 볼 파일
1. `05_Website/index.html`
2. `02_Visualization/KARA_Archive_Live_Demo.html`
3. `06_Distribution/SNS_Cards/`

---

# 🚀 빠른 시작 (Quick Start)

## 시나리오별 1분 진입

```
🎓 학자 → 04_Outreach/KARA_학술논문초록_패키지.md
💼 정부 → 03_Implementation/Government_Proposal/KARA_정부제안서.pdf
👨‍💻 개발자 → cd 03_Implementation/Database && docker compose up -d
🎨 디자이너 → 04_Outreach/KARA_Mobile_UI_Mockups.html
🎤 발표자 → 06_Distribution/Presentations/KARA_5분발표스크립트.md
📱 SNS → 06_Distribution/SNS_Cards/
🎬 PD → 06_Distribution/Presentations/KARA_다큐멘터리_시놉시스.md
🌐 시민 → 05_Website/index.html
```

---

# 📊 KARA Project 6단계 진화 과정

## Phase 1-6 요약 (변경 없음)

| Phase | 시기 | 핵심 산출물 |
|-------|------|------------|
| 1 | 2026.01-03 | 23개 문서 (NARA 25 RG 분석) |
| 2 | 2026.04 | HTML + PPT + Live Demo |
| 3 | 2026.05 (3주) | PostgreSQL DB + 정부 PDF + API |
| 4 | 2026.05 (1주) | 학술 초록 + 모바일 UI |
| 5 | 2026.05 (3주) | GitHub Pages 사이트 |
| 6 | 2026.05 (1주) | SNS 카드 + 발표 + 다큐 |

## v2.1 추가 사항 (2026.05.16)

- ✅ 모든 산출물의 NARA 통계 최신화 (약 135억 페이지 기준)
- ✅ NLK 3.25M 페이지 수집 사실 추가
- ✅ PostgreSQL 18.x + PostGIS 3.6 기술 스택
- ✅ Claude Opus 4.7 + GPT-5.5 + Gemini 3.1 통합
- ✅ 국가기록원 2026 최신 활동 반영

---

# 📜 핵심 메시지 (10가지 + v2.1 추가)

## 1️⃣ 5,000,000+ Pages
미국 NARA에는 한국 관련 자료가 500만 페이지 이상.

## 2️⃣ 150+ Record Groups
150개 이상의 RG, 20,000개의 박스.

## 3️⃣ 108 Years
1882년 ~ 1990년의 한국 역사가 미국에 기록.

## 4️⃣ 6 Years · 42억원
6년 동안 42억 원의 예산으로 발굴·디지털화·공개.

## 5️⃣ World's First 15-Dimensional Metadata
세계 최초의 15차원 메타데이터 시스템.

## 6️⃣ AI Integration (UPDATED)
**Claude Opus 4.7 (2026.04 출시)** + **GPT-5.5** + **Gemini 3.1 Pro**.
F1 인물 0.94, 장소 0.91, 사건 0.88.

## 7️⃣ Free for All Citizens
모든 자료는 시민에게 무료. 웹·모바일·API 3중 플랫폼.

## 8️⃣ Sovereign Act
한국이 자신의 역사를 스스로 재구성하는 주권적 행위.

## 9️⃣ Global Model
일본 JACAR, 영국 TNA, 러시아 RGAVMF로 확장.

## 🔟 Soli Deo Gloria
오직 하나님께만 영광을.

## v2.1 추가: 1️⃣1️⃣ NLK Foundation
**국립중앙도서관이 이미 수집한 325만 페이지** 위에 KARA가 200만+ 페이지를 더하고 15차원 메타데이터로 재구성.

---

# 🔧 시스템 요구사항 (v2.1 업데이트)

## 최소 사양
- 웹 브라우저 (Chrome 130+, Safari 18+)
- PDF 뷰어

## 권장 사양
- Microsoft Office 2024
- VS Code (마크다운 미리보기)

## 개발자 사양 (UPDATED)
- **PostgreSQL 18.x+** (또는 Docker)
- **Python 3.13+**
- **Node.js 22 LTS+**
- **Docker Desktop 4.30+**
- **Git 2.45+**

## AI API (v2.1 신규 추가)
- Anthropic API (Claude Opus 4.7)
  - https://platform.claude.com
- OpenAI API (GPT-5.5)
  - https://platform.openai.com
- Google AI API (Gemini 3.1 Pro)
  - https://aistudio.google.com

---

# 🎬 6개월 활용 로드맵 (v2.1)

## Month 1 (2026.06): 학습
- ✅ 00_ULTIMATE_GUIDE.md (v2.1) 정독
- ✅ NLK 3.25M 페이지 현황 파악
- ✅ Live Demo 체험

## Month 2 (2026.07): SNS 캠페인
- ✅ SNS 카드 8장 인스타그램 시리즈 (8주)
- ✅ NLK 3.25M 페이지를 "이미 시작된 여정"으로 강조
- ✅ KARA를 "다음 단계"로 위치

## Month 3 (2026.08): 학술 투고
- ✅ Claude Opus 4.7 분석 결과 포함하여 학술지 투고
- ✅ NLK 선행 사업 인용
- ✅ 광복 81주년 기념 학회 발표

## Month 4 (2026.09): 정부 제안
- ✅ 국가기록원 한-모로코 모델 적용 제안
- ✅ NLK + KARA + 국가기록원 3원 협력 모델
- ✅ 외교부·문체부·행안부 합동 제안

## Month 5 (2026.10): 방송 협력
- ✅ KBS 다큐플러스 시놉시스 제출
- ✅ 글라이스틴 대사 인터뷰 섭외 (94세, 시간 시급)
- ✅ NLK 해외기록담당관 인터뷰 추가

## Month 6 (2026.11): 종합 평가
- ✅ 모든 활용 결과 종합
- ✅ Phase 7 (실행 단계) 사업 입안
- ✅ 2027년 본격 추진

---

# 📚 추가 학습 자료

## 외부 참고 자료 (v2.1 최신화)

### NARA 직접 활용
- [NARA Catalog](https://catalog.archives.gov) — 5억+ 페이지 디지털화
- [NARA By the Numbers](https://www.archives.gov/about/info/national-archives-by-the-numbers) — 2026 최신 통계
- [Foreign Relations of the United States](https://history.state.gov)

### 한국 측 협력 기관
- [국립중앙도서관 NARA 자료](https://www.nl.go.kr/EN/contents/EN35401000000.do) — 3.25M 페이지
- [국가기록원](https://www.archives.go.kr/) — 한국 기록 정책
- [국사편찬위원회](https://www.history.go.kr/)
- [동북아역사재단](https://www.nahf.or.kr/)

### 학술 자료
- 한국기록관리학회: https://kams.or.kr
- 한국정치외교사학회: https://kapdh.or.kr
- 한국학중앙연구원: https://aks.ac.kr

### AI 모델 공식 문서 (v2.1 신규)
- [Claude Opus 4.7](https://docs.claude.com/) — Anthropic
- [GPT-5.5](https://platform.openai.com/docs) — OpenAI
- [Gemini 3.1 Pro](https://ai.google.dev/) — Google

---

# ⚖️ 라이선스 (변경 없음)

| 자료 유형 | 라이선스 |
|-----------|----------|
| 문서 (MD/HTML/PDF) | **CC BY 4.0** |
| 코드 (SQL/YAML/JS/CSS) | **MIT License** |
| 데이터 (Excel) | **CC0 Public Domain** |
| 디자인 (UI/PPT/PNG) | **CC BY-NC 4.0** |
| NARA 원본 자료 | **US Public Domain** |

---

# 🤝 연락처

- **사업 책임자**: 카일 (Kyle)
- **소속**: 행정안전부 국가기록원 기록관리교육센터
- **이메일**: kara.project@archives.go.kr
- **SNS**: @카일의_AI_기록관리
- **GitHub**: https://github.com/kara-project
- **웹사이트**: https://kara-project.archives.ai.kr

---

# 🎯 향후 비전 (2026-2050) v2.1

## 단기 (2026-2032): KARA Project 완수
- 6년 사업 완료
- NLK 기존 3.25M + 신규 200만 = **500만+ 페이지** 통합 디지털화
- 시민 100만+ 사용
- 학술 논문 100편+

## 중기 (2032-2040): 국제 확장
- 일본 JACAR (외교사료)
- 영국 TNA (Korean Affairs)
- 러시아 RGAVMF
- 중국 사회과학원

## 장기 (2040-2050): IKARN
- 50개국 통합 네트워크
- AI 기반 자동 분석 시스템
- 한국학 글로벌 패러다임 전환

---

# 📋 v2.0 → v2.1 변경사항 요약

| 영역 | v2.0 | v2.1 |
|------|------|------|
| 작성일 | 2026.05.16 (초안) | 2026.05.16 (최신 정보) |
| PostgreSQL | 16 | **18.x** |
| PostGIS | 3.4 | **3.6** |
| AI Primary | Claude Sonnet | **Claude Opus 4.7** |
| AI Secondary | GPT-5 | **GPT-5.5 / Pro** |
| AI Tertiary | (없음) | **Gemini 3.1 Pro** |
| NARA 페이지 (전체) | (언급 없음) | **약 135억 페이지** |
| NLK 기존 수집 | (언급 없음) | **3,254,748 페이지** |
| 국가기록원 활동 | (일반론) | **2026년 5월 활동 반영** |
| Python | 3.12 | **3.13** |
| Node.js | 20 | **22 LTS** |
| Next.js | 14 | **15** |
| React Native | 0.74 | **0.77** |

---

# ⚜️ Soli Deo Gloria ⚜️

```
"흩어진 기억을 모아, 잃어버린 역사를 되찾다."
```

**KARA Project**는 단순한 기록 발굴 사업이 아닙니다.

이것은 한국이 자신의 역사를 스스로 재구성하는 **주권적 행위**이며, 디지털 시대의 새로운 아카이브 패러다임을 제시하는 **시대적 도전**이며, 진실에 대한 시민의 권리를 실현하는 **민주적 실천**입니다.

이 ULTIMATE PORTFOLIO v2.1이 한국의 잃어버린 기억을 되찾는 첫 걸음이 되기를, 그리고 그 첫 걸음이 모든 한국인의 발걸음이 되기를 진심으로 바랍니다.

```
═══════════════════════════════════════════════════════════════
                    — Soli Deo Gloria —
                "오직 하나님께만 영광"

         "기록은 기억의 어머니이며,
          기억은 미래의 아버지이다."
═══════════════════════════════════════════════════════════════
```

---

**Version**: 2.1  
**Date**: 2026년 5월 16일  
**Author**: Kyle (카일)  
**Institution**: 행정안전부 국가기록원 기록관리교육센터  
**SNS**: [@카일의_AI_기록관리](https://instagram.com/카일의_AI_기록관리)  
**Website**: [kara-project.archives.ai.kr](https://kara-project.archives.ai.kr)  

© 2026 KARA Project · All Rights Reserved · Soli Deo Gloria
