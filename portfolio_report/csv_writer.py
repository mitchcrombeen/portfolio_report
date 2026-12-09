"""Takes the generated report and saves it in csv format"""
import csv


def csv_writer(report, filename):
    """saves the report data as a csv with the specified filename"""

    headers = [
        'symbol',
        'units',
        'cost',
        'latest_price',
        'book_value',
        'market_value',
        'gain_loss',
        'change'
        ]

    # number format for each column; symbol is already text
    FORMATS = {
        'symbol': 's',
        'units': '.0f',
        'cost': '.2f',
        'latest_price': '.2f',
        'book_value': '.2f',
        'market_value': '.2f',
        'gain_loss': '.2f',
        'change': '.4f',
    }

    with open(filename, 'w', newline='') as file:
        writer = csv.DictWriter(file, headers)
        writer.writeheader()

        #iterate through rows to apply formatting
        for row in report:

            # make a dictionary to add to
            formatted = {}

            # format the value and use column to index. add values to the new dict
            for column, spec in FORMATS.items():
                formatted[column] = format(row[column], spec)

            # write the formatted row to the csv
            writer.writerow(formatted)
