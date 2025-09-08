"""Simple program that adds two to a user-provided number"""


def add_two(input_value):
    """Return the input value increased by 2."""
    return input_value + 2


def main():
    """Prompt user for a number, add two, and print the result."""
    user_number = float(input("Enter a number here: "))
    my_number = add_two(user_number)
    print("Your final number plus two is:", my_number)


if __name__ == "__main__":
    main()
