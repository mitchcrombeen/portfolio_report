"""Contains functions used to calculate values from the raw data"""


def calculate_book_value(units, cost):
    """Calculates the book value given units and cost"""

    book_value = units * cost
    return book_value


def calculate_market_value(units, latest_price):
    """Calculates the book value given units and latest price"""

    market_value = units * latest_price
    return market_value


def gain_loss(market_value, book_value):
    """
    Calculates the gain or loss given
    the market value and book value
    """

    gainloss = market_value - book_value
    return gainloss


def percent_change(gainorloss, bookvalue):
    """
    Calculates the percent change given
    the book value and gain or loss
    """

    percentage = gainorloss/bookvalue
    return percentage
