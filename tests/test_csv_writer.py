"""Tests the write_csv function"""


from portfolio_report.csv_writer import csv_writer


def test_csv_writer(tmp_path):
    """
    Test csv_writer can save data in
    the report format as a csv with
    the correct name
    """

    report = [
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

    target = tmp_path / 'report.csv'

    csv_writer(report, target)

    assert target.exists()

    expected_output = [
        ('symbol,units,cost,latest_price,book_value,'
         'market_value,gain_loss,change'),
        'AAPL,10,180.00,204.29,1800.00,2042.90,242.90,0.1349',
        'MSFT,5,350.00,999.99,1750.00,4999.95,3249.95,1.8571',
        'GOOGL,8,140.00,284.56,1120.00,2276.48,1156.48,1.0326'
    ]

    assert target.read_text().splitlines() == expected_output
