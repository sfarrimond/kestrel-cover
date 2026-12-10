import pytest

from quote import monthly_premium


def test_standard_policy():
    assert monthly_premium(10_000) == pytest.approx(13.05)


def test_lowest_deductible_has_no_discount():
    assert monthly_premium(10_000, deductible=250) == pytest.approx(14.50)


def test_highest_deductible_gets_biggest_discount():
    assert monthly_premium(10_000, deductible=1000) == pytest.approx(11.60)


def test_bike_add_on():
    assert monthly_premium(10_000, bike=True) == pytest.approx(15.55)


def test_rejects_zero_value():
    with pytest.raises(ValueError):
        monthly_premium(0)


def test_rejects_unknown_deductible():
    with pytest.raises(ValueError):
        monthly_premium(10_000, deductible=750)