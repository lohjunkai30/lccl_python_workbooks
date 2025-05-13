"""
Exercise 71: Approximate π

The value of π can be approximated by the following infinite series:
π ≈ 3 + 4 / (2 × 3 × 4) − 4 / (4 × 5 × 6) + 4 / (6 × 7 × 8) − 4 / (8 × 9 × 10) + ...
Write a program that displays 15 approximations of π. The first approximation
should make use of only the first term from the infinite series. Each additional
approximation displayed by your program should include one more term in the series,
making it a better approximation of π than any of the approximations displayed previously.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 71: Approximate π
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['']
    >>> batch_size = 1
    >>> regex = r'\d\.\d{5}'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0][0:5]
    ['3.16666', '3.13333', '3.14523', '3.13968', '3.14271']

    >>> tests[0][5:10]
    ['3.14088', '3.14207', '3.14125', '3.14183', '3.14140']

    >>> tests[0][10:15]
    ['3.14173', '3.14147', '3.14168', '3.14151', '3.14165']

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
