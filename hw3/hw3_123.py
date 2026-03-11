# Question 1 == == == == ==


# Question 2 == == == == ==
def checkIdentifyUFO():
    """Test the identifyUFO function."""
    print()
    print("--------------------------------------")
    print("Testing identifyUFO")

    res = identifyUFO(True, 200, True)
    assert res == "It's a very smart bird."

    # TODO: Put your tests for the function below



    print("    identifyUFO passed all tests!")   # --- Leave this line as the last line in the function


# Question 3 == == == == ==
def isNumber(myString):
    """Function which takes a string as input and returns True if it can be interpreted as a number.
    i.e.converted into a float (and also therefore an int)"""
    try:
        float(myString)
        return True
    except ValueError:
        return False


# TODO: Put your definition of askUFOQuestions below


if __name__ == '__main__':
    print("Sample calls...")

    # ------- Sample call for identifyUFO
    print(identifyUFO(True, 200, True))
    print(identifyUFO(True, -0.7, False))
    print(identifyUFO(False, 200, True))
    print(identifyUFO(False, 10, False))

    # ------- Sample call for checkIdentifyUFO
    checkIdentifyUFO()

    # ------- Sample call for askUFOQuestions
    askUFOQuestions()
