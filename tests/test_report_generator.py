"""test functions in report_generator module"""


from portfolio_report.report_generator import (
    append_latest_prices,
    generate_report
)


def test_append_latest_prices(requests_mock):
    """
    Test that adds the key 'latest price'
    and the correct value to each
    row of a valid dataset
    """

    # generate dataset
    holdings = [
        {'symbol': 'AAPL', 'units': 10, 'cost': 180.00},
        {'symbol': 'MSFT', 'units': 5, 'cost': 350.00},
        {'symbol': 'GOOGL', 'units': 8, 'cost': 140.00}
    ]

    # setup one mock dictionary return per holding
    alpha_output_aapl = {
            "Global Quote": {
                "01. symbol": "AAPL",
                "05. price": "204.29",
                            }
                        }

    alpha_output_msft = {
            "Global Quote": {
                "01. symbol": "MSFT",
                "05. price": "999.99",
                            }
                        }

    alpha_output_googl = {
            "Global Quote": {
                "01. symbol": "GOOGL",
                "05. price": "284.55",
                            }
                        }

    # setup one mock request per holding
    urlaapl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=AAPL&apikey=testkey')
    requests_mock.get(urlaapl, json=alpha_output_aapl)

    urlmsft = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=MSFT&apikey=testkey')
    requests_mock.get(urlmsft, json=alpha_output_msft)

    urlgoogl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
                '&symbol=GOOGL&apikey=testkey')
    requests_mock.get(urlgoogl, json=alpha_output_googl)

    appended_data = append_latest_prices(holdings, 'testkey')

    expected_result = [
        {'symbol': 'AAPL',
         'units': 10,
         'cost': 180.00,
         'latest_price': 204.29},
        {'symbol': 'MSFT',
         'units': 5,
         'cost': 350.00,
         'latest_price': 999.99},
        {'symbol': 'GOOGL',
         'units': 8,
         'cost': 140.00,
         'latest_price': 284.55}
    ]

    assert appended_data == expected_result


def test_append_latest_prices_ignores_invalid_symbols(requests_mock):
    """
    If append_latest_prices is given a dataset containing invalid symbols,
    they are skipped and the process continues
    """

    # generate dataset
    holdings = [
        {'symbol': 'AAPLTYPEDINCORRECT', 'units': 10, 'cost': 180.00},
        {'symbol': 'MSFT', 'units': 5, 'cost': 350.00},
        {'symbol': 'GOOGL', 'units': 8, 'cost': 140.00}
    ]

    # setup one mock dictionary return per holding
    alpha_output_aapl = {
            "Global Quote": {}
                        }

    alpha_output_msft = {
            "Global Quote": {
                "01. symbol": "MSFT",
                "05. price": "999.99",
                            }
                        }

    alpha_output_googl = {
            "Global Quote": {
                "01. symbol": "GOOGL",
                "05. price": "284.55",
                            }
                        }

    # setup one mock request per holding
    urlaapl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=AAPLTYPEDINCORRECT&apikey=testkey')
    requests_mock.get(urlaapl, json=alpha_output_aapl)

    urlmsft = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=MSFT&apikey=testkey')
    requests_mock.get(urlmsft, json=alpha_output_msft)

    urlgoogl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
                '&symbol=GOOGL&apikey=testkey')
    requests_mock.get(urlgoogl, json=alpha_output_googl)

    appended_data = append_latest_prices(holdings, 'testkey')

    expected_result = [
        {'symbol': 'MSFT', 'units': 5, 'cost': 350.00, 'latest_price': 999.99},
        {'symbol': 'GOOGL', 'units': 8, 'cost': 140.00, 'latest_price': 284.55}
    ]

    assert appended_data == expected_result


def test_append_latest_prices_rounds_two_decimals(requests_mock):
    """
    Given latest price values with more than 2 decimals, test that
    append_latest_prices rounds them to 2 decimals
    """

    # generate dataset
    holdings = [
        {'symbol': 'AAPL', 'units': 10, 'cost': 180.00},
        {'symbol': 'MSFT', 'units': 5, 'cost': 350.00},
        {'symbol': 'GOOGL', 'units': 8, 'cost': 140.00}
    ]

    # setup one mock dictionary return per holding
    alpha_output_aapl = {
            "Global Quote": {
                "01. symbol": "AAPL",
                "05. price": "204.290909",
                            }
                        }

    alpha_output_msft = {
            "Global Quote": {
                "01. symbol": "MSFT",
                "05. price": "999.99111",
                            }
                        }

    alpha_output_googl = {
            "Global Quote": {
                "01. symbol": "GOOGL",
                "05. price": "284.556789999",
                            }
                        }

    # setup one mock request per holding
    urlaapl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=AAPL&apikey=testkey')
    requests_mock.get(urlaapl, json=alpha_output_aapl)

    urlmsft = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
               '&symbol=MSFT&apikey=testkey')
    requests_mock.get(urlmsft, json=alpha_output_msft)

    urlgoogl = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
                '&symbol=GOOGL&apikey=testkey')
    requests_mock.get(urlgoogl, json=alpha_output_googl)

    appended_data = append_latest_prices(holdings, 'testkey')

    expected_result = [
        {'symbol': 'AAPL',
         'units': 10,
         'cost': 180.00,
         'latest_price': 204.29},
        {'symbol': 'MSFT',
         'units': 5,
         'cost': 350.00,
         'latest_price': 999.99},
        {'symbol': 'GOOGL',
         'units': 8,
         'cost': 140.00,
         'latest_price': 284.56}
    ]

    assert appended_data == expected_result


def test_generate_report():
    """
    Test that given a valid dataset with
    latest prices appended, generate_report
    outputs a list of dictionaries, one
    list per holding, and dict keys symbol,
    cost, latest price, book value, market
    value, gain/loss, percent change
    """

    example_data = [
        {'symbol': 'AAPL',
         'units': 10,
         'cost': 180.00,
         'latest_price': 204.29},
        {'symbol': 'MSFT',
         'units': 5,
         'cost': 350.00,
         'latest_price': 999.99},
        {'symbol': 'GOOGL',
         'units': 8,
         'cost': 140.00,
         'latest_price': 284.56}
    ]

    output = generate_report(example_data)

    expected_result = [
        {
            'symbol': 'AAPL',
            'units': 10,
            'cost': 180.00,
            'latest_price': 204.29,
            'book_value': 1800.00,
            'market_value': 2042.90,
            'gain_loss': 242.90,
            'change': 0.1349
        },
        {
            'symbol': 'MSFT',
            'units': 5,
            'cost': 350.00,
            'latest_price': 999.99,
            'book_value': 1750.00,
            'market_value': 4999.95,
            'gain_loss': 3249.95,
            'change': 1.8571
        },
        {
            'symbol': 'GOOGL',
            'units': 8,
            'cost': 140.00,
            'latest_price': 284.56,
            'book_value': 1120.00,
            'market_value': 2276.48,
            'gain_loss': 1156.48,
            'change': 1.0326
        }
    ]

    assert output == expected_result
