"""
Exercise 30: Celsius to Fahrenheit and Kelvin (17 Lines)

Write a program that begins by reading a temperature from the user in degrees
Celsius. Then your program should display the equivalent temperature in degrees
Fahrenheit and degrees Kelvin. The calculations needed to convert between different
units of temperature can be found on the Internet.
"""


def main():
    r"""
    *******************************************************************************
    Exercise 30: Celsius to Fahrenheit and Kelvin
    *******************************************************************************

    >>> from testing import *
    >>> inputs = ['30.0', '-40.0']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    *******************************************************************************

    >>> sorted(tests[0])
    ['303.1', '86.0']

    >>> sorted(tests[1])
    ['-40.0', '233.1']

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
