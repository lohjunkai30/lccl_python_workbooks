"""
Exercise 53: Grade Points to Letter Grade

In the previous exercise you created a program that converted a letter grade into the
equivalent number of grade points. In this exercise you will create a program that
reverses the process and converts from a grade point value entered by the user to a
letter grade. Ensure that your program handles grade point values that fall between
letter grades. These should be rounded to the closest letter grade. Your program
should report A+ if the value entered by the user is 4.0 or more.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 53: Grade Points to Letter Grade
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['4.1', '4.0', '3.84', '3.19', '2.49', '1.8', '1.14', '0.5']
    >>> batch_size = 1
    >>> regex = r'[a-f][+-]?'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['a+']

    >>> tests[1]
    ['a']

    >>> tests[2]
    ['a-']

    >>> tests[3]
    ['b+']

    >>> tests[4]
    ['c+']

    >>> tests[5]
    ['c-']

    >>> tests[6]
    ['d']

    >>> tests[7]
    ['f']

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
