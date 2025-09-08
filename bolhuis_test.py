"""Simple program that lets the user add two or a custom number."""

def add_value(input_value, increment=2):
    """
    Return the input value increased by a specified increment.

    Args:
        input_value (float): The starting number.
        increment (float, optional): The value to add. Defaults to 2.

    Returns:
        float: The sum of input_value and increment.
    """
    return input_value + increment


def main():
    """Prompt user for a number, choose add-two or custom, then print the result."""
    user_number = float(input("Enter a number here: "))

    choice = input(
        "Type '2' to add two, or 'c' to add a custom number: "
    ).strip().lower()

    if choice == "2":
        my_number = add_value(user_number)
    elif choice == "c":
        increment_value = float(input("Enter the number to add: "))
        my_number = add_value(user_number, increment_value)
    else:
        print("Invalid choice. Defaulting to adding two.")
        my_number = add_value(user_number)

    print("Your final result is:", my_number)


if __name__ == "__main__":
    main()
