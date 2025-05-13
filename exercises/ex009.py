"""
Exercise 9: Compound Interest (19 Lines)

Pretend that you have just opened a new savings account that earns 4 percent interest
per year. The interest that you earn is paid at the end of the year, and is added to the
balance of the savings account. Write a program that begins by reading the amount of
money deposited into the account from the user. Then your program should compute
and display the amount in the savings account after 1, 2, and 3 years. Display each
amount so that it is rounded to 2 decimal places.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 9:  Calculating the compound interest for 3 years.
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1000.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_DOLLAR
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['$1040.00', '$1081.60', '$1124.86']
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
