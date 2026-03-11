import csv


def is_int_range(str_int, start, end):
    """
    Check if a string represent a number
    """
    try:
        i = int(str_int)
        if start <= i <= end:
            return True
        else:
            return False
    except ValueError:
        return False


def read_csv(csv_filename):
    """
    Build a list of dictionaries from a CSV file without converting numeric
    values into integers.

    :param csv_filename: the name of the CSV file to read
    :return: list of field names (column headers in the CSV file) and
    list of dictionaries holding the data (one dictionary for each row)
    """
    data_in = open(csv_filename, 'r')
    csv_reader = csv.DictReader(data_in)
    fields = csv_reader.fieldnames

    table = []
    for rowDict in csv_reader:
        table.append(rowDict)
    data_in.close()

    return fields, table


def print_table(table, fields, width=20):
    """
    Given a table that is a list of dictionaries, and a list of strings
    containing the fields and the order in which to print them, this prints
    the field titles, then the rows of the table, giving each field the input
    number of characters.
    """
    # print header
    header_row = ""
    for f in fields:
        print_f = f[:width].center(width)
        header_row += print_f + ' '
    print(header_row)

    # loop over rows
    for row in table:

        # print current row
        row_string = ""
        for f in fields:
            val = row[f]
            print_val = str(val)
            print_val = print_val[:width].center(width)
            row_string += print_val + ' '
        print(row_string)


def convert_field(table, field_name, data_type):
    """
    Convert data of a table field to the given data type

    :param table: A table with multiple fields represented as a list of dictionaries
    :param field_name: The field to change its data type
    :param data_type: The data type to change the field's data into
    :return: None, the function changes the field's data in place
    """
    for row in table:
        row[field_name] = data_type(row[field_name])


# TODO: write your convert_fields_to_int function below


# TODO: write your compute_total_pop_by_state function below


# TODO: write your compute_total_pop_by_age function below


# TODO: write your voters_more_than_500 function below


# TODO: write your pop_more_than function below


# TODO: write your voter_turnout function below

