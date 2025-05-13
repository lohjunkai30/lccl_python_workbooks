"""
Exercise 47: Season from Month and Day

The year is divided into four seasons: spring, summer, fall (or autumn), and winter.
For this exercise, we use the following dates:

    Season    First Day
    -------------------
    Spring    March 20
    Summer    June 21
    Fall      September 22
    Winter    December 21

This program determines the season based on the entered month and day.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 47: Season from Month and Day
    ***************************************************************************

    >>> from testing import *
    >>> inputs = [
    ... 'march', '19',
    ... 'march', '20',
    ... 'june', '20',
    ... 'june', '21',
    ... 'september', '21',
    ... 'september', '22',
    ... 'december', '20',
    ... 'december', '21',
    ... 'january', '1'
    ... ]
    >>> batch_size = 2
    >>> regex = r'spring|summer|fall|winter|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['winter']

    >>> tests[1]
    ['spring']

    >>> tests[2]
    ['spring']

    >>> tests[3]
    ['summer']

    >>> tests[4]
    ['summer']

    >>> tests[5]
    ['fall']

    >>> tests[6]
    ['fall']

    >>> tests[7]
    ['winter']

    >>> tests[8]
    ['winter']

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
