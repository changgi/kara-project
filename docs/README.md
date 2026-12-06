# 🏛️ KARA Project · GitHub Pages Site

> **Korean Archives Recovery from America**
> 미국 NARA 한국 관련 1차 사료 500만 페이지를 6년에 걸쳐 발굴·디지털화·공개하는 국책 사업

[![Deploy](https://github.com/kara-project/kara-project.archives.ai.kr/actions/workflows/deploy.yml/badge.svg)](https://github.com/kara-project/kara-project.archives.ai.kr/actions)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-blue)](LICENSE)
[![Soli Deo Gloria](https://img.shields.io/badge/-Soli%20Deo%20Gloria-b8860b?style=flat)](https://kara-project.archives.ai.kr/)

---

## 🌐 Live Site

**URL:** https://kara-project.archives.ai.kr/

이 저장소는 KARA Project의 공식 웹사이트 소스코드입니다. GitHub Pages를 통해 자동 배포됩니다.

## 📂 사이트 구조

```
kara-site/
├── 📄 index.html                    ← 메인 랜딩 (한글)
├── 📄 404.html                      ← 404 페이지
├── 📄 sitemap.xml                   ← SEO 사이트맵
├── 📄 robots.txt                    ← 크롤러 가이드
├── 📄 .nojekyll                     ← Jekyll 처리 비활성화
│
├── 📁 about/                        ─ 프로젝트 소개
├── 📁 archive/                      ─ 작동 데모 (12개 문서 검색)
├── 📁 papers/                       ─ 학술 자료 (4개 트랙 초록)
├── 📁 api/                          ─ API 문서 + OpenAPI YAML
├── 📁 mobile/                       ─ 모바일 UI 목업
├── 📁 proposal/                     ─ 정부 제안서 + PDF 다운로드
├── 📁 en/                           ─ 영문 버전
│
├── 📁 assets/
│   ├── css/main.css                 ← 공용 스타일시트
│   ├── js/main.js                   ← 공용 JavaScript
│   └── img/                         ← 이미지 자원
│
└── 📁 .github/workflows/
    └── deploy.yml                   ← GitHub Actions 자동 배포
```

## 🚀 로컬 실행

### 옵션 1: Python 내장 서버
```bash
git clone https://github.com/kara-project/kara-project.archives.ai.kr.git
cd kara-project.archives.ai.kr
python3 -m http.server 8000
# → http://localhost:8000
```

### 옵션 2: Node.js serve
```bash
npx serve .
# → http://localhost:3000
```

### 옵션 3: VS Code Live Server
1. VS Code에서 폴더 열기
2. Live Server 확장 설치
3. `index.html` 우클릭 → "Open with Live Server"

## 🌍 GitHub Pages 배포

### 자동 배포 (권장)
저장소 `main` 브랜치에 푸시하면 GitHub Actions가 자동으로 배포합니다.

```bash
git add .
git commit -m "Update content"
git push origin main
# → 1-2분 후 자동 배포 완료
```

### 수동 설정
1. GitHub 저장소 → Settings → Pages
2. **Source**: Deploy from a branch
3. **Branch**: `main` / root (`/`)
4. Save → 자동 배포

### Custom Domain 설정
1. Settings → Pages → Custom domain
2. `kara.archives.go.kr` 입력
3. DNS에 CNAME 레코드 추가:
   ```
   kara.archives.go.kr → kara-project.archives.ai.kr
   ```

## 🎨 디자인 시스템

### 색상 토큰
```css
--brand-primary:   #8B1A1A   /* Berry Red */
--brand-secondary: #1E3A5F   /* Navy Blue */
--brand-accent:    #B8860B   /* Antique Gold */
--brand-ink:       #1A1612   /* Deep Ink */
--surface-base:    #FAF7F2   /* Warm Off-white */
--surface-paper:   #F5F0E6   /* Cream Paper */
```

### 타이포그래피
- **Display:** Cormorant Garamond (Italic 강조)
- **Body:** Noto Serif KR
- **Mono:** JetBrains Mono

### 미학 (Aesthetic)
- Craft paper 질감 (SVG fractal noise)
- TOP SECRET 도장 스타일
- 정부 공문 양식 영감

## 📊 사이트 통계

| 항목 | 수치 |
|------|------|
| 페이지 수 | 8 (한글 7 + 영문 1) |
| 총 파일 | 13+ |
| 총 용량 | ~700KB (PDF 제외) |
| Lighthouse 성능 | 95+ 목표 |
| 모바일 호환 | ✅ 완전 반응형 |
| 접근성 | WCAG 2.1 AA |

## ✨ 핵심 기능

### 🔍 Archive (작동 데모)
- 12개 실제 NARA 문서
- 한↔영 동의어 자동 매핑
- 분류·시기·RG 필터링
- 인터랙티브 SVG 한반도 지도
- 1880-1990 타임라인
- 15차원 메타데이터 분석 모달

### 📚 Papers
- 4개 학술지 트랙 (한국학·기록학·디지털인문학·정보학)
- 영문 250 단어 + 한글 700자
- BibTeX 인용 형식

### ⚡ API
- OpenAPI 3.0 YAML 다운로드
- 40+ 엔드포인트 문서화
- 4단계 인증 등급

### 📱 Mobile
- 8개 화면 미리보기
- React Native 디자인 토큰
- 8 컬러 토큰

### 📜 Proposal
- 27페이지 PDF 직접 다운로드
- 9개 챕터 미리보기
- 예산 시각화

## 🔧 기술 스택

- **순수 HTML/CSS/JS** (프레임워크 없음)
- **Google Fonts** (Cormorant Garamond, Noto Serif KR, JetBrains Mono)
- **GitHub Pages** (정적 호스팅)
- **GitHub Actions** (자동 배포)

빌드 도구나 npm 의존성 없이 작동합니다.

## 🧪 검증

### Lighthouse 점수 목표
- Performance: 95+
- Accessibility: 100
- Best Practices: 100
- SEO: 100

### W3C 검증
```bash
# HTML 검증
npx html-validate "**/*.html"

# Link checker
npx broken-link-checker http://localhost:8000
```

### Cross-browser 테스트
- ✅ Chrome 120+
- ✅ Safari 17+
- ✅ Firefox 121+
- ✅ Edge 120+
- ✅ Mobile Safari (iOS 17+)
- ✅ Chrome Mobile (Android 14+)

## 📝 기여 방법

### 콘텐츠 업데이트
1. 해당 페이지의 `index.html` 편집
2. 커밋 메시지: `[content] 페이지명 업데이트 - 변경 내용`
3. PR 생성

### 스타일 수정
1. `assets/css/main.css` 편집
2. 디자인 토큰 변경 시 모든 페이지 영향 확인
3. 커밋 메시지: `[style] 변경 내용`

### 새 페이지 추가
1. 새 디렉토리 생성 (예: `/newpage/`)
2. `index.html` 작성 (기존 페이지 템플릿 활용)
3. 네비게이션 메뉴에 링크 추가
4. `sitemap.xml`에 URL 추가

## 📜 라이선스

| 자료 | 라이선스 |
|------|----------|
| HTML/CSS/JS 코드 | MIT |
| 콘텐츠 (문서/이미지) | CC BY 4.0 |
| PDF 제안서 | CC BY-NC 4.0 |
| OpenAPI YAML | MIT |

## 🤝 연락처

- **사업 책임자:** 카일 (Kyle)
- **소속:** 행정안전부 국가기록원 기록관리교육센터
- **이메일:** kara.project@archives.go.kr
- **SNS:** [@카일의_AI_기록관리](https://instagram.com/카일의_AI_기록관리)
- **이슈:** [GitHub Issues](https://github.com/kara-project/kara-project.archives.ai.kr/issues)

## 📜 라이선스 명시

```
Copyright (c) 2026 KARA Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

---

## ⚜️ Soli Deo Gloria

> *"흩어진 기억을 모아, 잃어버린 역사를 되찾다."*
>
> KARA Project는 단순한 기록 발굴 사업이 아닙니다. 이것은 한국이 자신의 역사를 스스로 재구성하는 **주권적 행위**입니다.

[**🌐 사이트 방문 →**](https://kara-project.archives.ai.kr/)

— Kyle (카일) · 2026
