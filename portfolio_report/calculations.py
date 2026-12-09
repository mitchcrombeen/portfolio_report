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
    pass
