# test_purchase_analyzer.py

from purchase_analyzer import (
    read_purchases,
    count_errors,
    total_spent,
    spent_by_category,
    top_n_expensive
)

twst = "purchases.txt"


def test_read_purchases_not_empty():
    purchases = read_purchases(twst)
    assert len(purchases) > 0


def test_skip_bad_lines():
    purchases = read_purchases(twst)
    for p in purchases:
        assert isinstance(p["price"], float)
        assert isinstance(p["qty"], float)


def test_count_errors():
    errors = count_errors(twst)
    assert errors > 0


def test_total_spent_positive():
    purchases = read_purchases(twst)
    total = total_spent(purchases)
    assert total > 0


def test_spent_by_category():
    purchases = read_purchases(twst)
    result = spent_by_category(purchases)
    assert "food" in result
    assert result["food"] > 0


def test_top_n():
    purchases = read_purchases(twst)
    top = top_n_expensive(purchases, 3)
    assert len(top) == 3
    assert top[0]["price"] * top[0]["qty"] >= top[1]["price"] * top[1]["qty"]
