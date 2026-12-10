"""test the calculations functions"""
import pytest

from portfolio_report.calculations import (
    calculate_book_value,
    calculate_market_value,
    gain_loss,
    percent_change
)


def test_calculate_book_value():
    """
    test calculate_book_value returns 500 given units=5 and cost=100
    """

    BV = calculate_book_value(5, 100.00)

    assert BV == pytest.approx(500.00)


def test_calculate_market_value():
    """
    test calculate_market_value returns 1000 given units=5 and cost=200
    """

    MV = calculate_market_value(5, 200)

    assert MV == pytest.approx(1000.00)


def test_gain_loss():
    """
    test gain_loss returns 500 given
    market value=1000 and book value=500
    """

    output = gain_loss(1000, 500)
    assert output == pytest.approx(500)


def test_percent_change():
    """
    Given a gain of 100 and a book value
    of 500, test percent_change returns 0.2
    """

    percentage = percent_change(100, 500)
    assert percentage == pytest.approx(0.2)
