"""
Exercise 39: Month Name to Number of Days

The length of a month varies from 28 to 31 days. In this exercise you will create
a program that reads the name of a month from the user as a string. Then your
program should display the number of days in that month. Display “28 or 29 days”
for February so that leap years are addressed.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 39: Month Name to Number of Days
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December', 'Invalid']
    >>> batch_size = 1
    >>> regex = r'31 days|28 or 29 days|30 days|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['31 days']

    >>> tests[1]
    ['28 or 29 days']

    >>> tests[2]
    ['31 days']

    >>> tests[3]
    ['30 days']

    >>> tests[4]
    ['31 days']

    >>> tests[5]
    ['30 days']

    >>> tests[6]
    ['31 days']

    >>> tests[7]
    ['31 days']

    >>> tests[8]
    ['30 days']

    >>> tests[9]
    ['31 days']

    >>> tests[10]
    ['30 days']

    >>> tests[11]
    ['31 days']

    >>> tests[12]
    ['invalid']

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
