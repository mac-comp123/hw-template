from hw3_123 import *

def test_askUFOQuestions():
    """Test the askUFOQuestions function."""
    print()
    print("--------------------------------------")
    print("Testing askUFOQuestions")

    print("As an interactive program, this has to be tested by multiple runs. On each run,")
    print("try both good and bad inputs, be sure to try all combinations, etc.")
    print("This test function ensures that askUFOQuestions does NOT return any meaningful value.")

    num_tests = 7
    for i in range(num_tests):
        print(f"Test {i}/{num_tests}")
        res = askUFOQuestions()
        assert res is None

    print("    askUFOQuestions passed tests... if you say so.")
