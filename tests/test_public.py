"""Public tests. Run: python -m pytest tests/"""
import math

import cost_lab
from llm import ask, count_tokens

PROMPT = "Can I return my phone after opening the box?"
ANSWER = "Yes, within 7 days if unopened."


def expected(model, prompt, answer):
    p = cost_lab.PRICES[model]
    return (count_tokens(prompt, model) * p["in"] + count_tokens(answer, model) * p["out"]) / 1_000_000


def test_gap1_chat_cost_large_model():
    got = cost_lab.chat_cost("large-model", PROMPT, ANSWER)
    assert isinstance(got, float), f"chat_cost returned {got!r}, expected a number of rupees"
    assert math.isclose(got, expected("large-model", PROMPT, ANSWER)), f"chat_cost returned {got}, expected {expected('large-model', PROMPT, ANSWER)}"


def test_gap2_monthly_cost_10000_chats():
    got = cost_lab.monthly_cost("large-model", PROMPT, ANSWER)
    assert got is not None and got is not Ellipsis, "monthly_cost returned nothing"
    assert math.isclose(got, expected("large-model", PROMPT, ANSWER) * 10_000), f"monthly_cost returned {got}, expected one chat x 10,000"


def test_gap3_compare_one_row_per_model():
    rows = cost_lab.compare(PROMPT)
    assert len(rows) == 2, f"compare returned {len(rows)} rows, expected one per model (2)"
    assert all(len(r) == 4 for r in rows), "each row must be (model, answer, seconds, cost)"


def test_prices_table_unchanged():
    assert cost_lab.PRICES == {"large-model": {"in": 250, "out": 1000}, "small-model": {"in": 15, "out": 60}}
