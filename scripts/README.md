# scripts/ — 산출물 생성 파이프라인

원본 생성 스크립트는 이전 세션 환경에 있었으며, 재현 방법은 다음과 같다.
(PROJECT_CONTEXT.md §4 참조)

## PPTX 재생성
```bash
npm install -g pptxgenjs react react-dom react-icons sharp
# build_pptx.js를 새로 작성하거나 assets/presentation.pptx를 unpack하여 수정
NODE_PATH=$(npm root -g) node build_pptx.js
soffice --headless --convert-to pdf KARA_v2.1_Presentation.pptx
pdftoppm -jpeg -r 100 KARA_v2.1_Presentation.pdf slide
```
- 디자인: CLAUDE.md 디자인 토큰 표 준수 (hex에 # 금지)
- 13장 구성은 PROJECT_CONTEXT.md §3-16 참조

## HTML → PNG 렌더 (인포그래픽/카드/포스터)
```python
# Playwright, device_scale_factor=2
context = await browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=2)
# body 배경 투명화 후 clip 스크린샷
```
- 정방형 1080×1080 / 포트레이트 1080×1350 / 포스터 900×1400
- 완성본 HTML 소스 참고: assets/nlk_dashboard.html (동일 토큰 체계)

— Soli Deo Gloria — · KARA Project v2.1
