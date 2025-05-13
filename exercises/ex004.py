"""
Exercise 4: Area of a Field (Solved, 15 Lines)

Create a program that reads the length and width of a farmer’s field from the user in
feet. Display the area of the field in acres.

Hint: There are 43,560 square feet in an acre.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 4: Area of a Field
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['43560.0','1','1000.0', '2000.5']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['1.0']

    >>> tests[1]
    ['45.9']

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
