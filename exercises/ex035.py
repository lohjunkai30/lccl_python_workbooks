"""
Exercise 35: Even or Odd? (Solved, 13 Lines)

Write a program that reads an integer from the user. Then your program should
display a message indicating whether the integer is even or odd.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 35: Even or Odd?
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['4', '5'] + ['1.0', '1.0']
    >>> batch_size = 1
    >>> regex = r'even|odd'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['even']

    >>> tests[1]
    ['odd']

    >>> tests[2]
    ["valueerror: invalid literal for int() with base 10: '1.0'"]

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
