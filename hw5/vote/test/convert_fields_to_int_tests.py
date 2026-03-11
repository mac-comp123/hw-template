from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int


def read_test_table():
    return read_csv("hw5/vote/test/test_data.csv")


def convert_fields_to_int_generic(fields_to_convert):
    fields, table = read_test_table()
    fields_to_keep = [field for field in fields if field not in fields_to_convert]

    convert_fields_to_int(table, fields_to_convert)

    # make sure all fields ought to convert are converted
    for field in fields_to_convert:
        for row in table:
            assert type(row[field]) is int

    # make sure all other fields are not converted
    for field in fields_to_keep:
        for row in table:
            assert type(row[field]) is str


def test_convert_fields_to_int_0fields():
    fields_to_convert = []
    convert_fields_to_int_generic(fields_to_convert)


def test_convert_fields_to_int_1field():
    fields_to_convert = ['Total population']
    convert_fields_to_int_generic(fields_to_convert)


def test_convert_fields_to_int_2fields():
    fields_to_convert = ['Total population',
                         'Total citizen population']
    convert_fields_to_int_generic(fields_to_convert)


def test_convert_fields_to_int_3fields():
    fields_to_convert = ['Total population',
                         'Total citizen population',
                         'Total registered']
    convert_fields_to_int_generic(fields_to_convert)


def test_convert_fields_to_int_4fields():
    fields_to_convert = ['Total population',
                         'Total citizen population',
                         'Total registered',
                         'Total voted']
    convert_fields_to_int_generic(fields_to_convert)
