"""
Exercise 32: Sum of the Digits in an Integer (18 Lines)

Develop a program that reads a four-digit integer from the user and displays the sum
of its digits. For example, if the user enters 3141 then your program should display
3 + 1 + 4 + 1 = 9.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 32: Sum of the Digits in an Integer
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['3141']
    >>> batch_size = 1
    >>> regex = r'\d+ \+ \d+ \+ \d+ \+ \d+ = \d+'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['3 + 1 + 4 + 1 = 9']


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
