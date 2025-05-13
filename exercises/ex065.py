"""
Write a program that displays a temperature conversion table for degrees Celsius and
degrees Fahrenheit. The table should include rows for all temperatures between 0
and 100 degrees Celsius that are multiples of 10 degrees Celsius. Include appropriate
headings on your columns. The formula for converting between degrees Celsius and
degrees Fahrenheit can be found on the Internet.
"""


def main():
    """
    ***************************************************************************
    Exercise 65: Temperature Conversion Table (22 Lines)
    ***************************************************************************

    >>> main()  # doctest: +REPORT_NDIFF
    +------------+------------+
    |  Celsius   | Fahrenheit |
    +------------+------------+
    |     0      |    32.0    |
    |     10     |    50.0    |
    |     20     |    68.0    |
    |     30     |    86.0    |
    |     40     |   104.0    |
    |     50     |   122.0    |
    |     60     |   140.0    |
    |     70     |   158.0    |
    |     80     |   176.0    |
    |     90     |   194.0    |
    |    100     |   212.0    |
    +------------+------------+

    ***************************************************************************
    Hints:
        - Each column has a width of 12. '+------------+' = 12'-', 2'+'
        - You may want to copy and paste some part of the output
        - Use f-strings to format the output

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
