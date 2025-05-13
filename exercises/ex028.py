"""
Exercise 28: Body Mass Index (14 Lines)

Write a program that computes the body mass index (BMI) of an individual. Your
program should begin by reading a height and weight from the user. Then it should
use one of the following two formulas to compute the BMI before displaying it.

If you read the height in inches and the weight in pounds then body mass index is
computed using the following formula:
    BMI = (weight) / (height × height) × 703

If you read the height in meters and the weight in kilograms then body mass index
is computed using this slightly simpler formula:
    BMI = (weight) / (height × height)
"""


def main():
    r"""
    ***************************************************************************
    Exercise 28: Body Mass Index
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['70.0', '1.75']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['22.8']

    ***************************************************************************
    Compute BMI using height in meters and the weight in kilograms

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
