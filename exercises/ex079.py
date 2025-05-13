"""
Exercise 79: Greatest Common Divisor

The greatest common divisor of two positive integers, n and m, is the largest number,
d, which divides evenly into both n and m. There are several algorithms that can be
used to solve this problem, including:

1. Initialize d to the smaller of m and n.
2. While d does not evenly divide m or d does not evenly divide n do:
    - Decrease the value of d by 1.
3. Report d as the greatest common divisor of n and m.

Write a program that reads two positive integers from the user and uses this algorithm
to determine and report their greatest common divisor.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 79: Greatest Common Divisor
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['55', '500', '270', '192']
    >>> batch_size = 2
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['5']

    >>> tests[1]
    ['6']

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
