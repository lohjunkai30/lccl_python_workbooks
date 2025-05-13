"""
Exercise 7: Sum of the First n Positive Integers (Solved, 11 Lines)

Write a program that reads a positive integer, n, from the user and then displays the
sum of all of the integers from 1 to n. The sum of the first n positive integers can be
computed using the formula

            (n)(n +1)
    sum  =  ---------
                2

"""


def main():
    r"""
    ***************************************************************************
    Exercise 7:  Sum of the First n Positive Integers.
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10', '1.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['55.0']

    >>> tests[1]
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
