"""
Exercise 92: Ordinal Date to Gregorian Date (103 Lines)

Create a function that takes an ordinal date, consisting of a year and a day within
that year, as its parameters. The function will return the day and month correspond-
ing to that ordinal date as its results. Ensure that your function handles leap years
correctly.

Use your function, as well as the to_ordinal_date function that you wrote previ-
ously, to create a program that reads a date from the user. Then your program should
report a second date that occurs some number of days later. For example, your pro-
gram could read the date a product was purchased and then report the last date that
it can be returned (based on a return period that is a particular number of days), or
your program could compute the due date for a baby based on a gestation period of
280 days. Ensure that your program correctly handles cases where the entered date
and the computed date occur in different years.
"""

from ex091 import to_ordinal_date


def to_gregorian_date(ordinal: int, year: int) -> tuple[int, int, int]:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> to_gregorian_date(1, 2022)
    (1, 1, 2022)

    >>> to_gregorian_date(100, 2023)
    (10, 4, 2023)

    >>> to_gregorian_date(60, 2024)  # leap year
    (29, 2, 2024)

    >>> to_gregorian_date(400, 2024)  # rollover
    (3, 2, 2025)

    """
    # TODO: Your code below
    days_in_month = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12:31}
    def leapyear(year):
        year = float(year)
        if year % 400 == 0:
            return True
        else:
            if year % 100 == 0:
                return False
            else:
                if year % 4 == 0:
                    return True
                else:
                    return False
    if leapyear(year):
        days_in_month[2] +=1
    total_days_endmonth = 0
    month = 1
    while total_days_endmonth <  ordinal:
        total_days_endmonth += days_in_month[month]
        month +=1

        
    


def main():
    """
    ***************************************************************************
    Exercise 92: Ordinal Date to Gregorian Date
    ***************************************************************************
    Test or demonstrate your code here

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
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
