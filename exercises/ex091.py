"""
Exercise 91: Gregorian Date to Ordinal Date

An ordinal date consists of a year and a day within it, both of which are integers.
The year can be any year in the Gregorian calendar while the day within the year ranges
from one, which represents January 1, through to 365 (or 366 if the year is a leap year)
which represents December 31. Ordinal dates are convenient when computing differences
between dates that are a specific number of days (rather than months). For example,
ordinal dates can be used to easily determine whether a customer is within a 90-day
return period, the sell-by date for a food product based on its production date,
and the due date for a baby.

Write a function named to_ordinal_date that takes three integers as parameters.
These parameters will be a day, month, and year respectively. The function should
return the day within the year for that date as its only result. Create a main program
that reads a day, month, and year from the user and displays the day within the year
for that date. Your main program should only run when your file has not been imported
into another program.
"""


def to_ordinal_date(day: int, month: int, year: int) -> int:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> to_ordinal_date(1, 1, 2023)
    1
    >>> to_ordinal_date(31, 12, 2023)
    365
    >>> to_ordinal_date(23, 7, 2023)
    204
    >>> to_ordinal_date(28, 2, 2023)
    59


    >>> to_ordinal_date(28, 2, 1900)    # Not a leap year
    59
    >>> to_ordinal_date(29, 2, 2024)    # Leap year
    60
    >>> to_ordinal_date(1, 3, 2024)     # Leap year
    61


    >>> to_ordinal_date(0, 1, 2023)     # Invalid date
    Traceback (most recent call last):
        ...
    ValueError: Invalid date
    >>> to_ordinal_date(30, 2, 2023)    # Invalid date
    Traceback (most recent call last):
        ...
    ValueError: Invalid date
    >>> to_ordinal_date(31, 11, 2023)   # Invalid date
    Traceback (most recent call last):
        ...
    ValueError: Invalid date
    >>> to_ordinal_date(1, 13, 2023)    # Invalid month
    Traceback (most recent call last):
        ...
    ValueError: Invalid date

    """
    # TODO: Your code below
    ordinal_dates = {0:0, 1: 31, 2: 59, 3: 90, 4: 120, 5: 151, 6: 181, 7: 212, 8: 243, 9: 273, 10: 304, 11: 334, 12:365}
    if month not in ordinal_dates:
        raise ValueError("Invalid date")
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
        for i in range(2,13):
            ordinal_dates[i] +=1
    days_in_month = ordinal_dates[month] - ordinal_dates[month-1]
    if day>days_in_month or day==0:
        raise ValueError("Invalid date")
    return ordinal_dates[month-1]+day



def main():
    """
    ***************************************************************************
    Exercise 91: Gregorian Date to Ordinal Date
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    day = int(input())
    month = int(input())
    year = int(input())
    print(ordinal_date(day, month, year))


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
