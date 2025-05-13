"""
Exercise 52: Letter Grade to Grade Points

At a particular university, letter grades are mapped to grade points in the following
manner:

Letter Grade    Points
----------------------
A+              4.0
A               4.0
A-              3.7
B+              3.3
B               3.0
B-              2.7
C+              2.3
C               2.0
C-              1.7
D+              1.3
D               1.0
F               0.0

Write a program that begins by reading a letter grade from the user. Then your
program should compute and display the equivalent number of grade points. Ensure
that your program generates an appropriate error message if the user enters an invalid
letter grade.
"""


def main():
    r"""
    **************************************************************************
    Exercise 52: Letter Grade to Grade Points
    **************************************************************************

    >>> from testing import *
    >>> inputs = [
    ...     'A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-',
    ...     'D+', 'D', 'F', 'E', 'G', 'Invalid', ''
    ... ]
    >>> batch_size = 1
    >>> regex = f'{REGEX_FLOAT_1DP}|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]  # A+
    ['4.0']

    >>> tests[1]  # A
    ['4.0']

    >>> tests[2]  # A-
    ['3.7']

    >>> tests[3]  # B+
    ['3.3']

    >>> tests[4]  # B
    ['3.0']

    >>> tests[5]  # B-
    ['2.7']

    >>> tests[6]  # C+
    ['2.3']

    >>> tests[7]  # C
    ['2.0']

    >>> tests[8]  # C-
    ['1.7']

    >>> tests[9]  # D+
    ['1.3']

    >>> tests[10]  # D
    ['1.0']

    >>> tests[11]  # F
    ['0.0']

    >>> tests[12]  # E
    ['invalid']

    >>> tests[13]  # G
    ['invalid']

    >>> tests[14]  # Invalid input
    ['invalid']

    >>> tests[15]  # Empty input
    ['invalid']

    **************************************************************************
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
