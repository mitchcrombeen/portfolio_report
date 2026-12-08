"""accepts input csvs and returns them as a list of dictionaries"""

import csv

def csv_reader(input_csv):
    """
    accepts a csv containing headers symbol, units, and cost and returns as an ordered dict
    """
    data_list = []

    with open(input_csv, newline='') as file:
        data = csv.DictReader(file)

        for row in data:
            data_list.append(row)

    return data_list
