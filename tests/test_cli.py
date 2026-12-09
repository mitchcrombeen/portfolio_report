"""test functions related ot the commmand line interface"""


from portfolio_report.cli import get_args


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