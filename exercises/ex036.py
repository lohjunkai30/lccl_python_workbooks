"""
Exercise 36: Dog Years (22 Lines)

It is commonly said that one human year is equivalent to 7 dog years. However, this
simple conversion fails to recognize that dogs reach adulthood in approximately two
years. As a result, some people believe that it is better to count each of the first two
human years as 10.5 dog years, and then count each additional human year as 4 dog
years.

Write a program that implements the conversion from human years to dog years
described in the previous paragraph. Ensure that your program works correctly for
conversions of less than two human years and for conversions of two or more human
years. Your program should display an appropriate error message if the user enters
a negative number.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 36: Dog Years
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1.0', '3.0', '-1']
    >>> batch_size = 1
    >>> regex = f'{REGEX_FLOAT_1DP}|error'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['10.5']

    >>> tests[1]
    ['25.0']

    >>> tests[2] # age cannot be negative
    ['error']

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
