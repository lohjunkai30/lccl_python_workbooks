"""
Exercise 26: Current Time (10 Lines)

Python’s time module includes several time-related functions. One of these is the
asctime function, which reads the current time from the computer’s internal clock
and returns it in a human-readable format. Use this function to write a program that
displays the current time and date. Your program will not require any input from the
user.
"""

import time


def main():
    r"""
    ***************************************************************************
    Exercise 25: Current Time
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['']
    >>> batch_size = 1
    >>> regex = r"\w{3}\s+\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}\s+\d{4}"
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> len(tests[0]) > 0
    True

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
