"""게이트의 게이트 — check_invariants.py 자체의 회귀 테스트.

이 세션에서 게이트 규칙은 4회 정제되었다(거짓 양성 3종 허용 + 자기 제외).
그 각각을 픽스처로 고정해, 미래의 규칙 수정이 과거의 학습을 되돌리지 못하게 한다.
— Soli Deo Gloria — · KARA Project v2.1
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from check_invariants import scan  # noqa: E402


def run_on(tmp_path: Path, name: str, content: str):
    (tmp_path / name).write_text(content, encoding="utf-8")
    checked, failures, warns = scan(tmp_path)
    return failures, warns


# ---------- 진짜 결함은 반드시 잡아야 한다 ----------

def test_catches_v1_current_version_claim(tmp_path):
    """실전 적발 사례: 사이트 푸터 'v1.0' 현재버전 주장."""
    f, _ = run_on(tmp_path, "footer.html",
                  "<div>© 2026 KARA Project · v1.0 · MIT</div>\nSoli Deo Gloria")
    assert any("v1.0" in msg for _, msg in f), "v1.0 현재버전 주장을 놓침"


def test_catches_wrong_nlk_number(tmp_path):
    f, _ = run_on(tmp_path, "doc.md", "NLK는 3,254,784 페이지를 수집했다\nSoli Deo Gloria")
    assert any("3,254,784" in msg for _, msg in f), "NLK 수치 오타를 놓침"


def test_catches_wrong_total_number(tmp_path):
    f, _ = run_on(tmp_path, "doc.md", "최종 5,358,000 페이지\nSoli Deo Gloria")
    assert any("5,358,000" in msg for _, msg in f)


def test_catches_old_model_id(tmp_path):
    f, _ = run_on(tmp_path, "api.md", "기본 모델 claude-opus-4-5 사용\nSoli Deo Gloria")
    assert any("구세대 모델" in msg for _, msg in f)


def test_catches_gleysteen_age_typo(tmp_path):
    f, _ = run_on(tmp_path, "doc.md", "글라이스틴 대사(93세) 인터뷰\nSoli Deo Gloria")
    assert any("나이" in msg for _, msg in f)


def test_warns_missing_signature(tmp_path):
    _, w = run_on(tmp_path, "doc.md", "서명 없는 산출물 문서")
    assert any("Soli Deo Gloria" in msg for _, msg in w)


# ---------- 학습된 거짓 양성은 다시 울리면 안 된다 ----------

def test_allows_version_comparison_table(tmp_path):
    """1차 가동 거짓 양성 20건의 유형: 'v1.0 → v2.1' 비교 서술."""
    f, _ = run_on(tmp_path, "doc.md", "| 영역 | v1.0 | v2.1 |\n기존 v1.0 대비 보강\nSoli Deo Gloria")
    assert not f, f"비교 서술을 오탐: {f}"


def test_allows_parenthetical_reference(tmp_path):
    """2차 가동 거짓 양성: '제안서(v1.0, 27페이지)' 기존 문서 참조."""
    f, _ = run_on(tmp_path, "doc.md", "기존 정부 제안서(v1.0, 27페이지)에 첨부\nSoli Deo Gloria")
    assert not f, f"괄호 참조를 오탐: {f}"


def test_allows_defect_history_narrative(tmp_path):
    """4차 가동 거짓 양성: '푸터 v1.0 결함 적발·수정' 이력 서술."""
    f, _ = run_on(tmp_path, "doc.md", "사이트 푸터 v1.0 잔존 결함 1건 적발·수정 완료\nSoli Deo Gloria")
    assert not f, f"결함 이력 서술을 오탐: {f}"


def test_skips_self(tmp_path):
    """3차 가동 거짓 양성: 검사기가 자기 메시지 템플릿을 적발하는 재귀."""
    src = Path(__file__).parent.parent / "scripts" / "check_invariants.py"
    (tmp_path / "check_invariants.py").write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    checked, f, _ = scan(tmp_path)
    assert not f, f"자기 적발 재귀 재발: {f}"


def test_correct_values_pass(tmp_path):
    f, _ = run_on(tmp_path, "good.md",
                  "NLK 3,254,748 + KARA = 5,358,037 · Box 3303 · 긴급도 0.98\n"
                  "글라이스틴(94세) · PostgreSQL 18.x · claude-opus-4-7\n— Soli Deo Gloria —")
    assert not f, f"정상 수치를 오탐: {f}"


def test_skips_test_fixtures(tmp_path):
    """5차 가동 학습: tests/의 의도적 결함 픽스처는 스캔 제외."""
    sub = tmp_path / "tests"; sub.mkdir()
    (sub / "test_fixture.py").write_text("나쁜 예시: 3,254,784 · v1.0 · MIT", encoding="utf-8")
    checked, f, _ = scan(tmp_path)
    assert not f, f"테스트 픽스처를 오탐: {f}"
