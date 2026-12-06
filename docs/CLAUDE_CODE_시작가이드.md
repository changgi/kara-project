# KARA Project × Claude Code 시작 가이드

> Windows 11 환경 기준 · 2026.05.16

---

## 1단계: 레포 준비 (5분)

```powershell
# 1. 작업 폴더 생성 — 경로에 공백 없는 위치 권장!
#    (사용자 폴더 "Windows11 K"에 공백이 있으므로 C:\dev 같은 경로 추천)
mkdir C:\dev
cd C:\dev

# 2. kara-project-claude-code.zip을 C:\dev에 복사 후 압축 해제
Expand-Archive kara-project-claude-code.zip -DestinationPath .
cd kara-project

# 3. Git 초기화 (버전 관리 시작)
git init
git add .
git commit -m "[init] KARA v2.1 포트폴리오 초기 커밋"
```

## 2단계: Claude Code 실행

```powershell
# 한국어 파일명 깨짐 방지
chcp 65001

cd C:\dev\kara-project
claude
```

`.claude/settings.json`에 권한이 사전 승인되어 있어 Read/Edit/node/python/git 등은
반복 확인 없이 진행됩니다. (rm -rf, force push는 차단)

## 3단계: 첫 프롬프트 (복사해서 사용)

```
이 레포는 KARA Project v2.1 포트폴리오야.
CLAUDE.md와 docs/PROJECT_CONTEXT.md를 읽고,
(1) 프로젝트 현재 상태를 5줄로 요약하고
(2) 백로그 중 다음 작업으로 무엇이 좋을지 제안해줘.
```

## 레포 구조 요약

```
kara-project/
├── CLAUDE.md                ← Claude Code 지침 (불변 수치·디자인 토큰·작업 규칙)
├── README.md
├── .claude/settings.json    ← 권한 사전 승인
├── docs/
│   ├── PROJECT_CONTEXT.md   ← ★ 전체 인수인계 문서 (제일 먼저 읽힐 것)
│   ├── ULTIMATE_GUIDE.md    ← 종합 매뉴얼
│   ├── MASTER_DOCUMENT.md   ← 사업 기획서
│   ├── 발표스크립트_5분.md / 학술논문초록_패키지.md / 다큐멘터리_시놉시스.md
│   ├── 정부제안서_보완자료.md / 한국어형태소분석_가이드.md / CHANGELOG.md
├── database/                ← PostgreSQL 18.4 docker-compose (즉시 실행 가능)
├── api/openapi.yaml         ← OpenAPI 3.1 사양
├── site/                    ← GitHub Pages 웹사이트 (/v2.1/ 페이지 포함)
├── assets/                  ← 인포그래픽·포스터·PPTX·대시보드
└── scripts/README.md        ← PPTX/PNG 재생성 파이프라인 가이드
```

## 추천 작업 시나리오별 프롬프트

### A. Live Demo v2.1 (백로그 1순위)
```
assets/nlk_dashboard.html의 디자인 토큰을 참고해서
KARA_Archive_Live_Demo.html v2.1을 만들어줘.
요구사항: 광주/트루먼/김대중 3개 샘플 문서 검색 데모,
소스 필터(NLK/KARA/전체), 15차원 메타데이터 패널, Claude Opus 4.7 분석 결과 목업.
CLAUDE.md의 불변 수치를 반드시 지켜.
```

### B. 웹사이트 로컬 확인 및 개선
```
site/를 로컬 서버로 띄우고 /v2.1/ 페이지를 검토한 뒤,
모바일 반응형에서 깨지는 부분을 찾아 수정해줘.
```

### C. DB 스키마 실제 구현
```
database/docker-compose.yml을 실행하고,
docs/MASTER_DOCUMENT.md의 15차원 메타데이터 표를 기반으로
01_schema.sql(15개 테이블 + JSONB + PostGIS)과
02_seed_data.sql(광주 전문 등 샘플 12건)을 작성해줘.
```

### D. 논문 본문 집필
```
docs/학술논문초록_패키지.md의 Version B(기록학) 초록을 기반으로
한국기록관리학회지 투고용 본문(국문, 15,000자)을 docs/논문_기록학_본문.md로 작성해줘.
서론-이론적 배경-15차원 설계-재카탈로깅 방법론-광주 사례-결론 구조로.
```

### E. v2.2 준비
```
docs/CHANGELOG.md에 v2.2 섹션을 추가하고,
NARA MOU 체결을 가정한 변경 계획을 초안으로 잡아줘.
```

## Windows 주의사항 (기존 세션에서 확인된 이슈)

| 이슈 | 대응 |
|------|------|
| 사용자 경로 공백 ("Windows11 K") | 레포는 C:\dev 등 공백 없는 경로에 배치 |
| 훅 에러 | 훅 스크립트 경로를 항상 큰따옴표로 감싸기 |
| 한국어 파일명 깨짐 | PowerShell에서 `chcp 65001` 먼저 실행 |
| npm 글로벌 모듈 못 찾음 | `$env:NODE_PATH = npm root -g` 설정 후 node 실행 |
| PPTX 렌더 검증 | soffice(LibreOffice)+poppler 필요 — 없으면 PowerPoint로 직접 열어 확인 |

— Soli Deo Gloria — · KARA Project v2.1 · @카일의_AI_기록관리
