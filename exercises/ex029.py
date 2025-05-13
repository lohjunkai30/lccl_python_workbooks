"""
Exercise 29: Wind Chill (Solved, 22 Lines)

When the wind blows in cold weather, the air feels even colder than it actually is
because the movement of the air increases the rate of cooling for warm objects, like
people. This effect is known as wind chill.

In 2001, Canada, the United Kingdom and the United States adopted the following
formula for computing the wind chill index. Within the formula, Ta is the air temperature
in degrees Celsius and V is the wind speed in kilometers per hour.

    WCI = 13.12 + 0.6215 * Ta - 11.37 * V^0.16 + 0.3965 * Ta * V^0.16

Write a program that begins by reading the air temperature and wind speed from the
user. Once these values have been read, your program should display the wind chill
index rounded to the closest integer.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 29: Wind Chill
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['-5.0', '20.0']
    >>> batch_size = 2
    >>> regex = REGEX_NUMBER
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['-12']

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
        print(f"{doctests.failed} test(s) failed!")
    print("=" * 75)

    print("main():")
    main()
