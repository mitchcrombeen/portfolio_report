"""tests the get_market_data function"""
from portfolio_report.market_data import get_market_data


def test_get_market_data_retrieves_latest_price(requests_mock):
    """
    Given a valid symbol and API key, get_market_data
    returns the latest price as a float
    """

    # define a mock output dictionary
    alpha_output_googl = {
            "Global Quote": {
                "01. symbol": "GOOGL",
                "02. open": "290.0000",
                "03. high": "302.9135",
                "04. low": "270.4076",
                "05. price": "284.5500",
                "06. volume": "29859326",
                "07. latest trading day": "2026-12-08",
                "08. previous close": "287.7500",
                "09. change": "-3.2000",
                "10. change percent": "-1.1121%"
                            }
                        }

    # setup the mock request
    url = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
           '&symbol=GOOGL&apikey=testkey')
    requests_mock.get(url, json=alpha_output_googl)

    # call get_market_data on the mocked request and check value
    assert get_market_data('GOOGL', 'testkey') == 284.5500


def test_get_market_data_warns_and_returns_None_for_invalid_symbol(
        capsys, requests_mock):
    """
    Given a symbol that cannot be found or that does not
    contain a stock price, warn the user and return None
    """

    # make an empty response, returned by alpha vantage if symbol is not found
    alpha_output_empty = {
            "Global Quote": {}
                        }

    # setup the mock request
    url = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
           '&symbol=GOOGLYWOOGLY&apikey=testkey')
    requests_mock.get(url, json=alpha_output_empty)

    # store the function output and capture any text
    output = get_market_data('GOOGLYWOOGLY', 'testkey')
    captured = capsys.readouterr()

    assert output is None
    assert captured.out == ('WARNING: No price was '
                            'found for GOOGLYWOOGLY holding\n')


def test_get_market_data_handles_non_200_status_codes(requests_mock, capsys):
    """
    If an api responds with a status code other than 200,
    get_market_data should return None and print a warning
    """

    # setup the mock request
    url = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
           '&symbol=GOOGL&apikey=testkey')
    requests_mock.get(url, status_code=429)

    # store the function output and capture any text
    output = get_market_data('GOOGL', 'testkey')
    captured = capsys.readouterr()

    assert output is None
    errormessage = 'WARNING: GOOGL Data retrieval failed: status code 429\n'
    assert captured.out == errormessage


def test_get_market_data_warns_and_returns_None_for_no_global_quote(
        capsys, requests_mock):
    """
    Given a symbol that cannot be found or that does not
    contain a stock price, warn the user and return None
    """

    # make an empty response, returned by alpha vantage if symbol is not found
    alpha_output_empty = {
            'Information': 'rate limit nessage'
                        }

    # setup the mock request
    url = ('https://www.alphavantage.co/query?function=GLOBAL_QUOTE'
           '&symbol=GOOGLYWOOGLY&apikey=testkey')
    requests_mock.get(url, json=alpha_output_empty)

    # store the function output and capture any text
    output = get_market_data('GOOGLYWOOGLY', 'testkey')
    captured = capsys.readouterr()

    assert output is None
    assert captured.out == ('WARNING: No price was '
                            'found for GOOGLYWOOGLY holding\n')
