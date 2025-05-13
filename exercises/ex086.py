"""
Exercise 86: Taxi Fare (22 Lines)

In a particular jurisdiction, taxi fares consist of a base fare of $4.00, plus $0.25
for every 140 meters travelled. Write a function that takes the distance travelled (in
kilometers) as its only parameter and returns the total fare as its only result. Write a
main program that demonstrates the function.

Hint: Taxi fares change over time. Use constants to represent the base fare and
the variable portion of the fare so that the program can be updated easily when
the rates increase.s

"""


def calculate_fare(distance_km: float) -> float:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> calculate_fare(0)
    4.0
    >>> calculate_fare(1.4)
    6.5
    >>> calculate_fare(0.28)
    4.5

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 86: Taxi Fare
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
