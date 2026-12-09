"""
functions in this module call calculation
functions and organize outputs into a report format
"""


from portfolio_report.market_data import get_market_data


def append_latest_prices(data, apikey):
    """
    given holding data as a list of dictionaries,
    adds the latest price for each holding
    """

    # iterate through the dataset, one row per holding
    for row in data:

        # for each holding, call the get_market_value to retrieve the latest price
        symbol = row['symbol']
        latest_price = get_market_data(symbol, apikey)

        # add the price to the dictionary, skip if no value returned
        if latest_price:
            row['latest_price'] = round(latest_price,2)
        else:
            continue

    return data

def generate_report(data):
    """
    Given a valid dataset, generates a
    report in the format of a list of dictionaries,
    one list per holding, and dict keys symbol,
    cost, latest price, book value, market
    value, gain/loss, percent change
    """

    pass
