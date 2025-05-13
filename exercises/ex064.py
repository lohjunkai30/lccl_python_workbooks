"""
Exercise 64: Discount Table (18 Lines)

A particular retailer is having a 60 percent off sale on a variety of discontinued
products. The retailer would like to help its customers determine the reduced price
of the merchandise by having a printed discount table on the shelf that shows the
original prices and the prices after the discount has been applied. Write a program that
uses a loop to generate this table, showing the original price, the discount amount,
and the new price for purchases of $4.95, $9.95, $14.95, $19.95 and $24.95. Ensure
that the discount amounts and the new prices are rounded to 2 decimal places when
they are displayed.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 64: Discount Table (18 Lines)
    ***************************************************************************

    >>> main()  # doctest: +REPORT_NDIFF
    +------------+------------+------------+
    |  Original  |  Discount  |    New     |
    +------------+------------+------------+
    |   $4.95    |   -$2.97   |   $1.98    |
    |   $9.95    |   -$5.97   |   $3.98    |
    |   $14.95   |   -$8.97   |   $5.98    |
    |   $19.95   |  -$11.97   |   $7.98    |
    |   $24.95   |  -$14.97   |   $9.98    |
    +------------+------------+------------+

    ***************************************************************************
    Hints:
        - Each column has a width of 12. '+------------+' = 12'-', 2'+'
        - You may want to copy and paste some part of the output
        - Use f-strings to format the output

    """
    print("+------------+------------+------------+")
    print("|  Original  |  Discount  |    New     |")
    print("+------------+------------+------------+")

    # TODO: Complete the implementation of the table using a loop

    print("+------------+------------+------------+")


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
