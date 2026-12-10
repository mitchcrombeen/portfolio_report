"""accepts input csvs and returns them as a list of dictionaries"""

import csv


def csv_reader(input_csv):
    """
    accepts a csv containing headers symbol,
    units, and cost and returns as a list of
    dictionaries
    """
    data_list = []
    headings_to_keep = ['symbol', 'units', 'cost']

    # read the file
    with open(input_csv, newline='') as file:
        data = list(csv.DictReader(file))

        # check for at least one populated row
        if not data:
            raise ValueError('Input csv must contain at '
                             'least one holding entry')

        # parse through each row
        for row in data:
            parsed_row = {}

            # rewrite the row, keeping only the desired headings
            for heading in headings_to_keep:

                # check the source data contains the heading
                if heading not in row:
                    raise ValueError('Input csv must contain '
                                     'symbol, units, and cost columns')

                # add the data to the parsed row
                parsed_row[heading] = row[heading]

            # add the parsed row to the output
            data_list.append(parsed_row)

    return data_list


def string_converter(data):
    """
    takes a dataset ouput from csv_reader,
    converts the units and cost values to
    floats and rounds them to 2 decimal places
    """

    # iterate through the data
    for row in data:

        # store the strings as numbers
        units_number = float(row['units'])
        cost_number = float(row['cost'])

        # updated the dataset
        row['units'] = units_number
        row['cost'] = cost_number

    return data
