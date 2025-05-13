"""
Exercise 59: Next Day

Write a program that reads a date from the user and computes its immediate successor.
For example, if the user enters values that represent 2019-11-18 then your program
should display a message indicating that the day immediately after 2019-11-18 is
2019-11-19. If the user enters values that represent 2019-11-30 then the program
should indicate that the next day is 2019-12-01. If the user enters values that represent
2019-12-31 then the program should indicate that the next day is 2020-01-01. The
date will be entered in numeric form with three separate input statements; one for
the year, one for the month, and one for the day. Ensure that your program works
correctly for leap years.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 59: Next Day
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['2019', '11', '18', '2019', '11', '30', '2019', '12', '31', '2020', '2', '28']
    >>> batch_size = 3
    >>> regex = REGEX_DATE_YYYY_MM_DD
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['2019-11-19']

    >>> tests[1]
    ['2019-12-01']

    >>> tests[2]
    ['2020-01-01']

    >>> tests[3]
    ['2020-02-29']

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
