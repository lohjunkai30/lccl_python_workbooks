"""
Exercise 34: Day Old Bread (Solved, 19 Lines)

A bakery sells loaves of bread for $3.49 each. Day old bread is discounted by 60
percent. Write a program that begins by reading the number of loaves of day old
bread being purchased from the user. Then your program should display the regular
price for the bread, the discount because it is a day old, and the total price. Each of
these amounts should be displayed on its own line with an appropriate label. All of
the values should be displayed using two decimal places, and the decimal points in
all of the numbers should be aligned when reasonable values are entered by the user.
"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 34: Day Old Bread
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10']
    >>> batch_size = 1
    >>> regex = REGEX_STR_ANY
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> print(outputs[0]) # doctest: +REPORT_NDIFF
    -----------------------
    Regular price: $  34.90
    Discount:     -$  20.94
    -----------------------
    Total price:   $  13.96
    -----------------------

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
