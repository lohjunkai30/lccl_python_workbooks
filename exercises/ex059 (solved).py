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
    def leapyear(year):
        year = float(year)
        if year%400 == 0:
            return True
        else:
            if year%100 == 0:
                return False
            else:
                if year%4 == 0:
                    return True
                else:
                    return False

    year = int(input("Year: "))
    month = int(input("Month: "))
    day = int(input("Day: "))
    leap_year = leapyear(year)
    # 1,3,5,7,9,10,12 months are 31 days. 4,6,8,10 months are 30 days. 2 months are 28 days.
    # leap year only matters if it is february
    # increment the month only matters if it is the end of the month
    if (month in [1, 3, 5, 7, 9, 10, 12] and day == 31) or (
        month in [4, 6, 8, 11] and day == 30) or (month==2 and leap_year and day ==29) or (month==2 and not leap_year and day ==28):
        day = 1
        if month == 12:
            year +=1
            month = 1
        else:
            month +=1
    else:
        day+=1
    print(f"The date is {year}-{month:02d}-{day:02d}")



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
