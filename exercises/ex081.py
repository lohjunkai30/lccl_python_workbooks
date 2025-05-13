"""
Exercise 81: Binary to Decimal

Write a program that converts a binary (base 2) number to decimal (base 10). Your
program should begin by reading the binary number from the user as a string. Then
it should compute the equivalent decimal number by processing each digit in the
binary number. Finally, your program should display the equivalent decimal number
with an appropriate message.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 81: Binary to Decimal
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['0', '1', '1101', '1010', '100000']
    >>> batch_size = 1
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['0']

    >>> tests[1]
    ['1']

    >>> tests[2]
    ['13']

    >>> tests[3]
    ['10']

    >>> tests[4]
    ['32']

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
