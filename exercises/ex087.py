"""
Exercise 87: Shipping Calculator

An online retailer provides express shipping for many of its items at a rate of $10.95
for the first item in an order, and $2.95 for each subsequent item in the same order.
Write a function that takes the number of items in the order as its only parameter.
Return the shipping charge for the order as the function’s result. Include a main
program that reads the number of items purchased from the user and displays the
shipping charge.

"""


def calculate_fee(n_items: int) -> float:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> calculate_fee(0)
    0.0
    >>> calculate_fee(1)
    10.95
    >>> calculate_fee(3)
    16.85
    >>> calculate_fee(10)
    37.5

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 87: Shipping Calculator
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    ...


if __name__ == "__main__":
    import doctest

    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
