"""
sets up the command line interface,
allowing the project to be run from the
command line
"""


import argparse
import os

from portfolio_report.csv_reader import csv_reader, string_converter
from portfolio_report.csv_writer import csv_writer
from portfolio_report.report_generator import (
    append_latest_prices,
    generate_report
)

API_KEY_VARIABLE = 'ALPHAVANTAGE_API_KEY'


def get_args(args=None):
    """parses the arguments from the command line"""

    # define help text to save space
    source_h = 'path to the input csv'
    target_h = 'path for the output csv'

    parser = argparse.ArgumentParser()
    parser.add_argument("--source", help=source_h, required=True)
    parser.add_argument('--target', help=target_h, required=True)
    args = parser.parse_args(args)

    return args


def main(args=None):
    """
    Accepts a source csv path and an output csv path,
    generates a report summarizing performance of the
    stock holdings in the source csv.
    """

    # parse command line
    args = get_args(args)

    # retrieve data from source csv
    data = csv_reader(args.source)

    # convert relevant data to numbers
    data_as_floats = string_converter(data)

    # read the API key from the environment
    api_key = os.getenv(API_KEY_VARIABLE)

    # append the latest prices
    data_with_prices = append_latest_prices(data_as_floats, api_key)

    # generate the report
    report = generate_report(data_with_prices)

    # save as a csv
    csv_writer(report, args.target)
