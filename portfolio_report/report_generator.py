"""
functions in this module call calculation
functions and organize outputs into a report format
"""

from portfolio_report.market_data import get_market_data
from portfolio_report.calculations import (
    calculate_market_value,
    calculate_book_value,
    gain_loss,
    percent_change
)
import time


def append_latest_prices(data, apikey):
    """
    given holding data as a list of dictionaries,
    adds the latest price for each holding
    """

    #make new list so lines can be ommitted
    priced_data = []

    # iterate through the dataset, one row per holding
    for row in data:

        # for each holding, call the get_market_value to retrieve the latest price
        symbol = row['symbol']
        latest_price = get_market_data(symbol, apikey)

        # add the price to the dictionary, skip if no value returned
        if latest_price:
            row['latest_price'] = round(latest_price,2)
            priced_data.append(row)

        time.sleep(1)

    return priced_data

def generate_report(data):
    """
    Given a valid dataset, generates a
    report in the format of a list of dictionaries,
    one list per holding, and dict keys symbol,
    cost, latest price, book value, market
    value, gain/loss, percent change
    """

    # make an empty report to add to
    report = []

    # loop once for each holding
    for row in data:

        # make an empty dictionary
        current_holding = {}

        # add symbol
        current_holding['symbol'] = row['symbol']

        # add units
        current_holding['units'] = row['units']

        # add cost
        current_holding['cost'] = row['cost']

        # add latest_price
        current_holding['latest_price'] = row['latest_price']

        # add book value
        BV = calculate_book_value(row['units'], row['cost'])
        current_holding['book_value'] = round(BV, 2)

        # add market value
        MV = calculate_market_value(row['units'], row['latest_price'])
        current_holding['market_value'] = round(MV, 2)

        # add gain/loss
        gain = gain_loss(MV, BV)
        current_holding['gain_loss'] = round(gain, 2)

        # add percent change as change
        change = percent_change(gain, BV)
        current_holding['change'] = round(change, 4)

        report.append(current_holding)

    return report
