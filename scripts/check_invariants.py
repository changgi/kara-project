#!/usr/bin/env python3
"""
KARA v2.1 · 불변 수치 정합 게이트 (check_invariants.py)
========================================================
CLAUDE.md "절대 변경 금지(Invariants)" 표를 기계 검사로 강제한다.
v2.2 계획서 §6 발행 체크리스트 5단계("불변 수치 정합 스크립트 통과")의 구현체.

사용법:
    python3 check_invariants.py <검사 루트 폴더>
    종료 코드 0 = 게이트 통과, 1 = FAIL 존재

검사 3종:
  [A] 변형 적발 — 핵심 수치의 '비슷하지만 틀린' 변형 (오타·반올림·구버전)
  [B] 금지 잔존 — 구버전 표기(v1.0 등)가 산출물에 남아 있는지
  [C] 서명 규칙 — 산출물 문서에 Soli Deo Gloria 표기 존재

— Soli Deo Gloria — · KARA Project v2.1 · 2026
"""
from __future__ import annotations
import re, sys
from pathlib import Path

# ---------------------------------------------------------------- 불변 수치
# (정규식, 유일하게 허용되는 값, 설명)
VARIANT_RULES = [
    (re.compile(r"3,254,\d{3}"),  "3,254,748", "NLK 수집 페이지"),
    (re.compile(r"5,358,\d{3}"),  "5,358,037", "통합 최종 페이지"),
    (re.compile(r"Box\s+33\d{2}"), "Box 3303", "광주 전문 박스 번호"),
    # 긴급도/감성 — 광주 수치가 나오는 줄에서 0.9x 변형 적발
    (re.compile(r"긴급도[^\n]{0,20}0\.9\d"), None, "광주 긴급도(0.98만 허용)"),
]
GWANGJU_URGENCY = "0.98"

# 구버전·오기 금지 패턴 (파일 경로 예외 규칙 포함)
# v1.0은 '현재 버전 주장'일 때만 결함 — 같은 줄에 v2.x가 있거나 비교·이력 어휘가
# 있으면 정당한 서술이다 (1차 가동에서 거짓 양성 20건으로 학습된 규칙).
_COMPARE_CUES = re.compile(r"v2\.\d|기존|대비|변경|보강|→|유지|비교|\(v1\.0|적발|결함|수정|잔존")  # 괄호 참조·결함 이력 서술은 허용

def _v1_violation(line: str) -> bool:
    return bool(re.search(r"\bv1\.0\b", line)) and not _COMPARE_CUES.search(line)

FORBIDDEN = [
    (re.compile(r"PostgreSQL\s+1[45]\b"), "폐기 대상 PG 14/15 표기", lambda p: False),
    (re.compile(r"claude-opus-4-[0-6]\b"), "구세대 모델 ID", lambda p: False),
    (re.compile(r"3\.25\s*만(?!\s*페이지를|\s*장)"), "단위 오기(만/백만 혼동)", lambda p: False),
    (re.compile(r"글라이스틴[^\n]{0,15}9[0-35-9]세"), "글라이스틴 나이 오기(94세만 허용)", lambda p: False),
    (re.compile(r"4,[013-9]\d{2}백만원|4[13]억\s*원?\b"), "총예산 오기(4,200백만원/42억)", lambda p: False),
    # v2.2 수치 개정(2026-12-30, 사용자 결정 — V2.2_의사결정카드): 구 표기 역적발.
    # 역사 기록 문서(변경이력·사전점검·의사결정카드·제작기록)는 예외.
    (re.compile(r"(?<!약 1)30억\s*(페이지|장)|(?<![\d.])130억"), "NARA 구 수치(130억) — '약 135억'으로 개정됨",
     lambda p: any(k in p.name for k in ("CHANGELOG", "변경이력", "사전점검", "의사결정카드", "MAKING_OF", "제작과정기록", "PROJECT_CONTEXT", "check_invariants"))),
    # 참고문헌의 실제 문서명("PostgreSQL 18.4 release notes")은 보존 대상 — 줄 내 부정 탐색으로 예외.
    (re.compile(r"(PostgreSQL|PG|Postgres)\s*\*{0,2}18\.4\b(?![^\n]{0,40}release note)"), "PG 구 표기(18.4) — '18.x'로 개정됨",
     lambda p: any(k in p.name for k in ("CHANGELOG", "변경이력", "사전점검", "의사결정카드", "MAKING_OF", "제작과정기록", "PROJECT_CONTEXT", "check_invariants"))),
]

# 서명 규칙 적용 대상 (산출물 문서) / 제외 (데이터·설정 파일)
SIGN_EXT = {".md", ".html"}
SIGN_EXEMPT = {"robots.txt", "sitemap.xml", "404.html"}
SIGNATURE = "Soli Deo Gloria"

SCAN_EXT = {".md", ".html", ".yaml", ".yml", ".sql", ".py", ".json", ".txt", ".css", ".js"}


def scan(root: Path):
    failures, warns, checked = [], [], 0
    for f in sorted(root.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in SCAN_EXT:
            continue
        # 테스트 픽스처 제외: tests/ 아래와 test_*.py는 '의도적 결함 예시' 보관소다.
        # (게이트를 테스트하려면 나쁜 값을 담아야 하므로 — 5차 가동에서 학습)
        if "tests" in f.parts or f.name.startswith("test_"):
            continue
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except Exception as e:  # noqa: BLE001
            warns.append((f, f"읽기 실패: {e}"))
            continue
        checked += 1
        rel = f.relative_to(root)

        # [A] 변형 적발
        for rx, allowed, label in VARIANT_RULES:
            for m in rx.finditer(text):
                hit = m.group(0)
                if allowed is not None and hit != allowed:
                    failures.append((rel, f"[A] {label}: '{hit}' ≠ '{allowed}'"))
                if allowed is None and GWANGJU_URGENCY not in hit:
                    failures.append((rel, f"[A] {label}: '{hit}'"))

        # [B] 금지 잔존
        for rx, label, exempt in FORBIDDEN:
            if exempt(f):
                continue
            for m in rx.finditer(text):
                failures.append((rel, f"[B] {label}: '{m.group(0)}'"))
        # [B'] v1.0 현재-버전 주장 (줄 단위, 비교 맥락 제외)
        # 자기 자신(검사기 소스)의 메시지 템플릿은 제외 — 재귀 자기 적발 방지
        if "CHANGELOG" not in f.name and f.name != "check_invariants.py":
            for i, line in enumerate(text.splitlines(), 1):
                if _v1_violation(line):
                    failures.append((rel, f"[B] v1.0 현재버전 주장 (L{i}): '{line.strip()[:60]}'"))

        # [C] 서명 규칙
        if f.suffix.lower() in SIGN_EXT and f.name not in SIGN_EXEMPT:
            if SIGNATURE not in text:
                warns.append((rel, f"[C] '{SIGNATURE}' 서명 없음"))
    return checked, failures, warns


def arithmetic_check() -> list[str]:
    """[D] 산술 정합 — 통합 = NLK + KARA 신규가 수치로 성립하는지."""
    NLK, TOTAL, KARA_NEW = 3_254_748, 5_358_037, 2_103_289
    errs = []
    if NLK + KARA_NEW != TOTAL:
        errs.append(f"[D] 산술 불일치: {NLK:,} + {KARA_NEW:,} != {TOTAL:,}")
    return errs


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    checked, failures, warns = scan(root)
    failures += [(Path("(global)"), e) for e in arithmetic_check()]
    print(f"KARA Invariants Gate · root={root} · {checked}개 파일 검사")
    print("=" * 64)
    for rel, msg in failures:
        print(f"❌ FAIL  {rel}\n        {msg}")
    for rel, msg in warns:
        print(f"⚠️  WARN  {rel} — {msg}")
    print("=" * 64)
    print(f"결과: FAIL {len(failures)} · WARN {len(warns)} · 파일 {checked}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
