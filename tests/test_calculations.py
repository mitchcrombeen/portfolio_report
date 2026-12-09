"""test the calculations functions"""
import pytest

from portfolio_report.calculations import calculate_book_value

def test_calculate_book_value():
    """
    test calculate_book_value returns 500 given units=5 and cost=100
    """

    BV = calculate_book_value(5, 100.00)

    assert BV == pytest.approx(500.00)