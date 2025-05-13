"""
Exercise 6: Tax and Tip (Solved, 17 Lines)

The program that you create for this exercise will begin by reading the cost of a meal
ordered at a restaurant from the user. Then your program will compute the tax and
tip for the meal. Use your local tax rate when computing the amount of tax owing.

Compute the tip as 18 percent of the meal amount (without the tax). The output from
your program should include the tax amount, the tip amount, and the grand total for
the meal including both the tax and the tip. Format the output so that all of the values
are displayed using two decimal places.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 6:  Tax and Tip (Assume: 18% Tip, 9% GST)
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['12.3']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_DOLLAR
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> sorted(tests[0])
    ['$1.11', '$15.62', '$2.21']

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
