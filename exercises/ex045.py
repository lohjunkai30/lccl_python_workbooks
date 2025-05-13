"""
Exercise 45: Date to Holiday Name

Canada has three national holidays which fall on the same dates each year.

Holiday            Date
-------------------------
New Year's Day     January 1
Canada Day         July 1
Christmas Day      December 25

Write a program that reads a month and day from the user. If the month and day
match one of the holidays listed previously, then your program should display the
holiday’s name. Otherwise, your program should indicate that the entered month and
day do not correspond to a fixed-date holiday.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 45: Date to Holiday Name
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['january', '1', 'july', '1', 'december', '25', 'march', '15']
    >>> batch_size = 2
    >>> regex = r'new year\'s day|canada day|christmas day|no holiday'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ["new year's day"]

    >>> tests[1]
    ['canada day']

    >>> tests[2]
    ['christmas day']

    >>> tests[3]
    ['no holiday']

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
