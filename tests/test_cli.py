"""test functions related ot the commmand line interface"""


from portfolio_report.cli import get_args, main, API_KEY_VARIABLE
from unittest.mock import patch
import csv
import os


def test_get_args():
    """
    given a text with the input csv
    and output csv, parses into a namespace
    """

    args = get_args([
        '--source',
        'portfolio.csv',
        '--target',
        'report.csv'
    ])

    assert args.source == 'portfolio.csv'
    assert args.target == 'report.csv'


def test_main(tmp_path, requests_mock):
    """
    Test main accepts a valid source csv and
    saves the expected report as a csv.
    """

    # make temp paths for testing csvs
    source = tmp_path / 'portfolio.csv'
    target = tmp_path / 'report.csv'

    # generate data to be saved as a csv
    stocks = [
        {'symbol': 'AAPL', 'units': '10', 'cost': '180.00'},
        {'symbol': 'MSFT', 'units': '5', 'cost': '350.00'},
        {'symbol': 'GOOGL', 'units': '8', 'cost': '140.00'}
    ]

    # write the csv to be used as an input
    with open(source, 'w', newline='') as file:
        writer = csv.DictWriter(file, ['symbol', 'units', 'cost'])
        writer.writeheader()
        writer.writerows(stocks)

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

    with patch.dict(os.environ, {API_KEY_VARIABLE: 'testkey'}):
        main(['--source', str(source), '--target', str(target)])

    expected_output = [
        ('symbol,units,cost,latest_price,book_value,'
         'market_value,gain_loss,change'),
        'AAPL,10,180.00,204.29,1800.00,2042.90,242.90,0.1349',
        'MSFT,5,350.00,999.99,1750.00,4999.95,3249.95,1.8571',
        'GOOGL,8,140.00,284.56,1120.00,2276.48,1156.48,1.0326'
    ]

    assert target.read_text().splitlines() == expected_output


def test_main_failed_price_retrieval(tmp_path, requests_mock):
    """
    Test main omits holdings with failed price lookups
    and generates a report with the other holdings.
    """

    # make temp paths for testing csvs
    source = tmp_path / 'portfolio.csv'
    target = tmp_path / 'report.csv'

    # generate data to be saved as a csv
    stocks = [
        {'symbol': 'AAPL', 'units': '10', 'cost': '180.00'},
        {'symbol': 'MSFT', 'units': '5', 'cost': '350.00'},
        {'symbol': 'GOOGL', 'units': '8', 'cost': '140.00'}
    ]

    # write the csv to be used as an input
    with open(source, 'w', newline='') as file:
        writer = csv.DictWriter(file, ['symbol', 'units', 'cost'])
        writer.writeheader()
        writer.writerows(stocks)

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
            'Information': 'rate limit nessage'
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

    with patch.dict(os.environ, {API_KEY_VARIABLE: 'testkey'}):
        main(['--source', str(source), '--target', str(target)])

    expected_output = [
        ('symbol,units,cost,latest_price,book_value,'
         'market_value,gain_loss,change'),
        'AAPL,10,180.00,204.29,1800.00,2042.90,242.90,0.1349',
        'MSFT,5,350.00,999.99,1750.00,4999.95,3249.95,1.8571'
    ]

    assert target.read_text().splitlines() == expected_output
