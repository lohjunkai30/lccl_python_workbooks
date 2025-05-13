"""
Exercise 11: Fuel Efficiency (13 Lines)

In the United States, fuel efficiency for vehicles is normally expressed in miles-per-
gallon (MPG). In Canada, fuel efficiency is normally expressed in liters-per-hundred
kilometers (L/100km). Use your research skills to determine how to convert from
MPGtoL/100km.Then create a program that reads a value from the user in American
units and displays the equivalent fuel efficiency in Canadian units.

"""


def main():
    r"""
    ***************************************************************************
    Exercise 11: Converting fuel efficiency from MPG to L/100km.
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1.0', '2.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['235.2']

    >>> tests[1]
    ['117.6']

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
