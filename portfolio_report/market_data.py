"""
Given a stock holding symbol and an API key,
retrieves the latest price for that
holding and returns it as a float
"""

import requests


def get_market_data(symbol, API_key):
    """
    Given a stock holding symbol and an API key as text, retrieves the
    latest price for that holding from alpha vantage and returns it as
    a float
    """

    # prepare the request url and parameters
    alpha_url = 'https://www.alphavantage.co/query'
    parameters = {
        'function': 'GLOBAL_QUOTE', 'symbol': symbol, 'apikey': API_key
    }

    # retrieve the data
    response = requests.get(alpha_url, params=parameters)

    # check for a successful status code
    status = response.status_code
    if not status == 200:
        print(f'WARNING: {symbol} Data retrieval failed: status code {status}')
        return None

    # convert the response to a dictionary
    stock_data = response.json()

    # check the data contains a price value
    quote = stock_data.get('Global Quote', {})
    if '05. price' not in quote:
        print(f'WARNING: No price was found for {symbol} holding')
        return None

    # index into the data to get the price
    latest_price = float(stock_data['Global Quote']['05. price'])

    return latest_price
