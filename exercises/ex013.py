"""
Exercise 13: Making Change (Solved, 35 Lines)

Consider the software that runs on a self-checkout machine. One task that it must be
able to perform is to determine how much change to provide when the shopper pays
for a purchase with cash.

Write a program that begins by reading a number of cents from the user as an
integer. Then your program should compute and display the denominations of the
coins that should be used to give that amount of change to the shopper. The change
should be given using as few coins as possible. Assume that the machine is loaded
with pennies, nickels, dimes, quarters, loonies and toonies.

    A one dollar coin was introduced in Canada in 1987. It is referred to as a loonie
    because one side of the coin has a loon (a type of bird) on it. The two dollar
    coin, referred to as a toonie, was introduced 9 years later. It's name is derived
    from the combination of the number two and the name of the loonie

"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 13: Making Change
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['297']
    >>> batch_size = 1
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['1', '0', '3', '0', '2', '2']

    ***************************************************************************
    1 * 200 + 0 * 100 + 3 * 25 + 2 * 10 + 2 * 1 = 297
    ***************************************************************************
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
