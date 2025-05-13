"""
Exercise 21: Area of a Triangle

The area of a triangle can be computed using the following formula, where b is the
length of the base of the triangle, and h is its height:

    area=b×h /2

Write a program that allows the user to enter values for b and h.The program should
then compute and display the area of a triangle with base length b and height h.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 21: Area of a Triangle
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10.0', '5.0']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['25.0']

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
