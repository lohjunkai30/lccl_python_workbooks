"""
Exercise 54: Assessing Employees

At a particular company, employees are rated at the end of each year. The rating scale
begins at 0.0, with higher values indicating better performance and resulting in larger
raises. The value awarded to an employee is either 0.0, 0.4, or 0.6 or more. Values
between 0.0 and 0.4, and between 0.4 and 0.6 are never used. The meaning associated
with each rating is shown in the following table. The amount of an employee’s raise
is $2,400.00 multiplied by their rating.

    Rating      Meaning
    --------------------
    0.0         Unacceptable Performance
    0.4         Acceptable Performance
    0.6 or more Meritorious Performance

Write a program that reads a rating from the user and indicates whether the per-
formance for that rating is unacceptable, acceptable or meritorious. The amount
of the employee’s raise should also be reported. Your program should display an
appropriate error message if an invalid rating is entered.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 54: Assessing Employees
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['0.0', '0.4', '0.6', '0.3', '1.2']
    >>> batch_size = 1
    >>> regex = f'meritorious|unacceptable|acceptable|invalid|{REGEX_FLOAT_DOLLAR}'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['unacceptable', '$0.00']

    >>> tests[1]
    ['acceptable', '$960.00']

    >>> tests[2]
    ['meritorious', '$1440.00']

    >>> tests[3]
    ['invalid']

    >>> tests[4]
    ['meritorious', '$2880.00']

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
