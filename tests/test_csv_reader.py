"""tests functions required for reading the input csv"""

import csv
from portfolio_report.csv_reader import csv_reader

def test_csv_reader_outputs_list_of_dictionaries(tmp_path):
    """
    Given a csv containing the headers symbol, units, and cost for stock holdings,
    reads the file and returns the data as a list of dictionaries
    """

    #generate data to be saved as a csv
    stocks = [
        {'symbol': 'AAPL', 'units': '10', 'cost': '180.00'},
        {'symbol': 'MSFT', 'units': '5', 'cost': '350.00'},
        {'symbol': 'GOOGL', 'units': '8', 'cost': '140.00'}
    ]

    # make a path for the tester to generate a csv in
    mypath = tmp_path/"stocks.csv"

    # write the csv to be used as an input
    with open(mypath, 'w', newline='') as file:
        writer = csv.DictWriter(file, ['symbol', 'units', 'cost'])
        writer.writeheader()
        writer.writerows(stocks)

    output = csv_reader(mypath)

    assert output == stocks

def test_csv_reader_finds_columns_given_extra(tmp_path):
    """
    Given a csv with extra headers, the function finds and returns only symbol, units, and cost
    """
    #generate data with extra columns
    stocks = [
        {'symbol': 'AAPL', 'purchase date':'2026-01-01', 'units': '10', 'cost': '180.00','outlook':'positive'},
        {'symbol': 'MSFT', 'purchase date':'2026-01-02','units': '5', 'cost': '350.00','outlook':'positive'},
        {'symbol': 'GOOGL', 'purchase date':'2026-01-03','units': '8', 'cost': '140.00','outlook':'positive'}
    ]

    # make a path for the tester to generate a csv in
    mypath = tmp_path/"stocks.csv"

    # write the csv to be used as an input
    with open(mypath, 'w', newline='') as file:
        writer = csv.DictWriter(file, ['symbol','purchase date', 'units', 'cost','outlook'])
        writer.writeheader()
        writer.writerows(stocks)

    output = csv_reader(mypath)

    expected_result = [
        {'symbol': 'AAPL', 'units': '10', 'cost': '180.00'},
        {'symbol': 'MSFT', 'units': '5', 'cost': '350.00'},
        {'symbol': 'GOOGL', 'units': '8', 'cost': '140.00'}
    ]

    assert output == expected_result
