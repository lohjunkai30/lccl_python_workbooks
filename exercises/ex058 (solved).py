"""
Exercise 58: Is It a Leap Year?

Most years have 365 days. However, the time required for the Earth to orbit the Sun
is actually slightly more than that. As a result, an extra day, February 29, is included
in some years to correct for this difference. Such years are referred to as leap years.
The rules for determining whether or not a year is a leap year follow:
- Any year that is divisible by 400 is a leap year.
- Of the remaining years, any year that is divisible by 100 is not a leap year.
- Of the remaining years, any year that is divisible by 4 is a leap year.
- All other years are not leap years.

Write a program that reads a year from the user and displays a message indicating
whether or not it is a leap year.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 58: Is It a Leap Year?
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['2000', '1900', '2024', '2023']
    >>> batch_size = 1
    >>> regex = r'\d{4} (?:is|is not) a leap year'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['2000 is a leap year']

    >>> tests[1]
    ['1900 is not a leap year']

    >>> tests[2]
    ['2024 is a leap year']

    >>> tests[3]
    ['2023 is not a leap year']

    """
    # TODO: Your code below
    year = int(input("Please input a year: "))
    if year % 400 == 0:
        print(f"The year {year} is a leap year")
    else:
        if year % 100 == 0:
            print(f"The year {year} is NOT a leap year")
        else:
            if year % 4 == 0:
                print(f"The year {year} is a leap year")
            else:
                print(f"The year {year} is NOT a leap year")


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
