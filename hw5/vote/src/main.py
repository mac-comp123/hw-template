from hw5.vote.src.helpers import *


def print_menu():
    print()
    print("====================================================")
    print("Welcome to the Voter System")
    print("What do you want to do? [Choose from the menu below]")
    print("----------------------------------------------------")
    print("1 Show population for  a state")
    print("2 Show population for an age range")
    print("3 Show states with voters greater than 500 for an age range")
    print("4 Show states with more than a population value")
    print("5 Show voter turnout for an age group")
    print("0 Exit")
    print("----------------------------------------------------")


def print_goodbye():
    print()
    print("Thank you for using the Voter System")
    print("Goodbye")


def read_choice():
    choice_str = input("Enter your choice: ")
    while not is_int_range(choice_str, 0, 5):
        choice_str = input("Inlaid choice.  Try again: ")

    return int(choice_str)


def main():
    fields, table = read_csv("../data/voter_data.csv")
    convert_fields_to_int(table, ['Total population',
                                  'Total citizen population',
                                  'Total registered',
                                  'Total voted'])
    possible_age_groups = list({row['Age'] for row in table})
    possible_age_groups.sort()
    choice = 1
    while choice != 0:
        print_menu()
        choice = read_choice()

        match choice:
            case 1:
                state = input("Enter state name: ").upper()
                print(compute_total_pop_by_state(table, state))
            case 2:
                print("Age Ranges: ", possible_age_groups)
                age_range = input("Enter age range: ")
                print(compute_total_pop_by_age(table, age_range))
            case 3:
                print("Age Ranges: ", possible_age_groups)
                age_range = input("Enter age range: ")
                print(voters_more_than_500(table, age_range))
            case 4:
                pop_val = int(input("Enter population value: "))
                print(pop_more_than(table, pop_val))
            case 5:
                print("Age Ranges: ", possible_age_groups)
                age_range = input("Enter age range: ")
                print(voter_turnout(table, age_range))

    print_goodbye()


if __name__ == "__main__":
    main()
