"""
Exercise 10: Arithmetic

Create a program that reads two integers, a and b, from the user. Your program should
compute and display:
    •The sum of a and b
    •The difference when b is subtracted from a
    •The product of a and b
    •The quotient when a is divided by b
    •The remainder when a is divided by b
    •The result of log10 a
    •The result of ab

"""

import math


def main():
    r"""
    ***************************************************************************
    Exercise 10: Arithmetic
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['7', '4'] + ['1.0', '1.0']
    >>> batch_size = 2
    >>> regex = r'\b(?!7\b)(?!4\b)\d+(?:\.\d+)?\b'  # regex: numbers excluding 7 and 4
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['11', '3', '28', '1.75', '3', '0.8450980400142568', '2401']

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
