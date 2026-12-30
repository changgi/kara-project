"""D4/D5 실계산 파이프라인 단위 테스트 (pipeline/pipeline.py).

analyze_en은 순수 함수 — 결정적 입력에 결정적 출력을 요구한다.
analyze_ko는 kiwipiepy 가용 시에만 (미설치 환경 skip).
— Soli Deo Gloria — · KARA Project v2.1
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "pipeline"))
from pipeline import analyze_en  # noqa: E402

FLASH_TEXT = (
    "FLASH - SECRET - IMMEDIATE. Urgent.\n"
    "Troops opened fire on civilians. This appears to be a deliberate massacre.\n"
    "The government must act. Thousands could die."
)
CALM_TEXT = "The agreement brought peace and a stable recovery to the region."


def test_word_and_sentence_counts_are_exact():
    r = analyze_en("One two three. Four five.")
    assert r["word_count"] == 5
    assert r["sentence_count"] == 2


def test_modal_frequency_counts():
    r = analyze_en(FLASH_TEXT)
    assert r["modal_freq"].get("must") == 1
    assert r["modal_freq"].get("could") == 1
    assert "shall" not in r["modal_freq"]          # 0회는 생략


def test_urgency_orders_flash_above_calm():
    """절대값보다 중요한 성질: 긴급 전문이 평온 문서보다 반드시 높아야 한다."""
    assert analyze_en(FLASH_TEXT)["urgency_score"] > analyze_en(CALM_TEXT)["urgency_score"]
    assert analyze_en(FLASH_TEXT)["urgency_score"] <= 1.0   # 포화 상한


def test_sentiment_polarity_direction():
    assert analyze_en(FLASH_TEXT)["sentiment_lexical"] < 0
    assert analyze_en(CALM_TEXT)["sentiment_lexical"] > 0


def test_engine_field_declares_demo_nature():
    """정직성 계약: 출력은 자신이 전처리층임을 스스로 말해야 한다."""
    assert "claude-opus-4-7" in analyze_en(FLASH_TEXT)["engine"]


def test_empty_text_does_not_crash():
    r = analyze_en("")
    assert r["word_count"] == 0 and r["urgency_score"] == 0.0


kiwi_available = True
try:
    import kiwipiepy  # noqa: F401
except ImportError:
    kiwi_available = False


@pytest.mark.skipif(not kiwi_available, reason="kiwipiepy 미설치")
def test_ko_lexicon_entity_matching():
    from pipeline import analyze_ko
    r = analyze_ko("광주 도청 앞에서 계엄군이 발포했고 글라이스틴 대사가 보고했다.")
    assert "글라이스틴" in r["entities_lexicon"]["PER"]
    assert "광주" in r["entities_lexicon"]["LOC"]
    assert "계엄군" in r["entities_lexicon"]["ORG"]
    assert r["token_count"] > 0
