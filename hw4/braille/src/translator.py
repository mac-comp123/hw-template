"""
The script contain functions to translate English sentences to Braille
representation
"""

from hw4.braille.src.bd_manager import get_braille_dictionary
from hw4.braille.src.helper_funs import print_braille


def translate(sentence, bd):
    # TODO: write a docstring for the function then remove this line
    assert type(sentence) is str
    assert type(bd) is dict

    # TODO: implement for the function then remove this line


def translate_document(bd, file_name):
    """
    TODO: write a docstring for the function then remove this line
    """

    # TODO: implement the function then remove this line and the pass statement below
    pass


if __name__ == '__main__':
    bd = get_braille_dictionary()
    braille_rep = translate("Hi!", bd)
    print(braille_rep)
    print_braille(braille_rep)
