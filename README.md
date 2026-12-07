# KARA Project · v2.1

> 🔗 **쇼케이스 사이트**: https://kara-project.archives.ai.kr/ · 저장소는 **public** 입니다.

**Korean Archives Recovery from America** — 미국 NARA 등 해외에 소장된 한국 관련 기록
**500만 페이지**를 발굴·디지털화·재카탈로깅해 공개하는 국책 사업형 포트폴리오입니다.
"NLK가 디지털화한 것을, KARA가 지식화한다" — 국가서지(NLK) 3,254,748쪽과 KARA 신규 200만 쪽을
합쳐 **5,000,000+ 페이지** 규모를 상정합니다.

- **버전**: v2.1 (세션 최종 라운드)
- **상태**: 기획·기술 문서·OpenAPI·DB 스키마·발표/포스터/웹사이트까지 갖춘 **제안 패키지**
  (실서비스 코드가 아니라 설계·시연 산출물 중심)
- **주요 산출**: ULTIMATE GUIDE·MASTER DOCUMENT·5분 발표 스크립트·학술논문 초록·다큐 시놉시스·
  정부제안서 보완자료·형태소분석 가이드·CHANGELOG + OpenAPI 3.1 + PostgreSQL 18.4 스키마 +
  GitHub Pages 사이트 + PPTX(13장)·학회 포스터·인포그래픽·대시보드

---

## 출처 (세션)

- **Claude 웹세션**: 「Kara project NARA수집」 (`/chat/1859ddb5-c5e7-4a26-8319-af49ea60fc5c`, 2026-05-16~08-15, 32개 메시지)
- **추출 원본**: 세션 최종 아티팩트 `kara-project-claude-code.zip`(9.2MB, 60개 항목) — Claude Code로 바로 이어서 작업할 수 있도록 만든 레포 스냅샷
- **가이드**: `docs/CLAUDE_CODE_시작가이드.md` (세션 동봉, Windows 11 기준 실행 절차 + 작업 시나리오별 프롬프트 5종)
- 2026-12-06 레포화. 원본 구조를 유지하고 README·`.gitignore`(비밀값 패턴)·DB 비밀번호 마스킹만 보강했습니다.

---

## 구성

```
kara-project/
├── CLAUDE.md                  # Claude Code가 자동으로 읽는 프로젝트 지침(불변 수치·디자인 토큰·작업 규칙)
├── .claude/settings.json      # 권한 사전 승인
├── docs/
│   ├── PROJECT_CONTEXT.md     # ★ 전체 인수인계 문서
│   ├── ULTIMATE_GUIDE.md      # 사업 총괄 가이드
│   ├── MASTER_DOCUMENT.md     # 마스터 기획서
│   ├── CHANGELOG.md
│   ├── 발표스크립트_5분.md
│   ├── 학술논문초록_패키지.md
│   ├── 다큐멘터리_시놉시스.md
│   ├── 정부제안서_보완자료.md
│   ├── 한국어형태소분석_가이드.md
│   └── CLAUDE_CODE_시작가이드.md
├── database/                  # PostgreSQL 18.4 + PostGIS 3.6 + pgAdmin 9 + Elasticsearch/Mecab-ko (docker compose)
├── api/openapi.yaml           # OpenAPI 3.1 (검색·메타데이터·분류·통계)
├── docs/                      # GitHub Pages 게시본 (main /docs → kara-project.archives.ai.kr)
├── site/                      # 정적 사이트 작업본 (/, /v2.1/, /mobile/, /papers/, /proposal/, /en/) — docs/와 동일 구성
├── assets/                    # PPTX·학회 포스터·인포그래픽·대시보드 HTML·SNS 카드
└── scripts/                   # 재생성 파이프라인 가이드
```

---

## 시작하기

1. **Claude Code 사용자**: `CLAUDE.md` → `docs/PROJECT_CONTEXT.md` → `docs/CLAUDE_CODE_시작가이드.md` 순서로 읽기
2. **문서만 볼 때**: `docs/` — 기획·발표·학술·다큐·제안서 전체
3. **DB 실행**
   ```bash
   cd database
   cp .env.example .env        # POSTGRES_PASSWORD, PGADMIN_PASSWORD 지정
   docker compose up -d        # PostgreSQL 18.4 + PostGIS + pgAdmin(5050) + Elasticsearch(9200)
   ```
   초기 스키마/시드 파일(`01_schema.sql` 등)은 이 스냅샷에 포함되어 있지 않습니다.
   `database/README.md`의 설계를 따라 생성하거나 세션 원본을 참조하세요.
4. **웹사이트 미리보기**
   ```bash
   # 게시본(docs/)과 작업본(site/) 모두 같은 방식으로 미리볼 수 있습니다
   cd docs && python -m http.server 8000    # http://localhost:8000 (Pages 게시본)
   ```
5. **PPTX·포스터**: `assets/presentation.pptx`(13장) · `assets/academic_poster.png`(1800×2800, 90×140cm 인쇄 가능)

---

## 핵심 설계 (문서에 담긴 수치)

| 항목 | 내용 |
|---|---|
| 규모 | NLK 3,254,748쪽 + KARA 신규 2,000,000+ = **5,000,000+ 페이지** |
| 메타데이터 | **15차원** (인물·기관·장소·사건·시기·유형·언어·분류·권리·연계기록 등) |
| 파이프라인 | 5단계 — 수집 → 정제/OCR → 형태소 분석(Mecab-ko + khaiii) → 다중 LLM 라우팅(Claude·GPT·Gemini·Sonnet·DeepSeek) → 재카탈로깅·색인 |
| 시연 | 광주 5·18 관련 문서 검색 — 긴급도 **0.98**, 감정 -0.78, 신뢰도 0.72 |
| 성능(세션 검증값) | F1 인물 0.94 / 장소 0.91 / 사건 0.88, 응답 87ms |
| 로드맵 | 6년 단계별 3.32M → 5.36M 페이지 |

## 재사용 포인트

- **`CLAUDE.md` + `docs/PROJECT_CONTEXT.md`**: 대형 기록관리 프로젝트를 AI와 이어서 진행할 때의 인수인계 문서 서식으로 그대로 쓸 수 있습니다.
- **`api/openapi.yaml`**: 15차원 메타데이터 기반 검색 API 계약서 — 실제 구현 시 골격으로 사용.
- **`docs/`·`site/`**: 정적 사이트(국/영문·모바일·논문·제안서) — `docs/`가 GitHub Pages 게시본이고 `site/`는 같은 구성의 작업본입니다. 사업 소개 페이지 템플릿으로 쓸 수 있습니다.
- **`database/docker-compose.yml`**: PostgreSQL+PostGIS+pgAdmin+Elasticsearch(Mecab-ko)+Weaviate 구성 — 한국어 기록 검색 스택 참고.

## 보안

- DB 기본 비밀번호는 `<REDACTED_POSTGRES_PASSWORD>` / `<REDACTED_PGADMIN_PASSWORD>`로 마스킹했고,
  `database/.env.example`에서 실제 값을 지정하도록 바꿨습니다.
- `.env`, `private/`, 키 파일(`*.pem`, `*.key`)은 `.gitignore`로 제외됩니다.
- 문서의 이메일 주소(`kara.project@archives.go.kr` 등)는 **예시용 가상 주소**입니다.

— Soli Deo Gloria — · 국가기록원 기록관리교육센터 · @카일의_AI_기록관리
