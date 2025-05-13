"""
Exercise 24: Units of Time (22 Lines)

Create a program that reads a duration from the user as a number of days, hours,
minutes, and seconds. Compute and display the total number of seconds represented
by this duration.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 24: Units of Time
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1', '2', '3', '4'] + ['1.0', '2.0', '3.0', '4.0']
    >>> batch_size = 4
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['93784']

    >>> tests[1]
    ["valueerror: invalid literal for int() with base 10: '1.0'"]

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
