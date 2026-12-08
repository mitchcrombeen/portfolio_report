"""accepts input csvs and returns them as a list of dictionaries"""

import csv

def csv_reader(input_csv):
    """
    accepts a csv containing headers symbol, units, and cost and returns as an ordered dict
    """
    data_list = []
    headings_to_keep = ['symbol', 'units', 'cost']

    #read the file
    with open(input_csv, newline='') as file:
        data = csv.DictReader(file)

        #parse through each row
        for row in data:
            parsed_row = {}

            # rewrite the row, keeping only the desired headings
            for heading in headings_to_keep:
                parsed_row[heading] = row[heading]

            #add the parsed row to the output
            data_list.append(parsed_row)

    return data_list
