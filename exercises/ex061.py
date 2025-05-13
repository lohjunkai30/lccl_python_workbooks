"""
Exercise 61: Is a License Plate Valid?

In a particular jurisdiction, older license plates consist of three uppercase letters
followed by three digits. When all of the license plates following that pattern had
been used, the format was changed to four digits followed by three uppercase letters.
Write a program that begins by reading a string of characters from the user. Then
your program should display a message indicating whether the characters are valid
for an older style license plate or a newer style license plate. Your program should
display an appropriate message if the string entered by the user is not valid for either
style of license plate.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 61: Is a License Plate Valid?
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['ABC123', '1234XYZ', 'ABC12', '12XYZ34', 'abcdef']
    >>> batch_size = 1
    >>> regex = r'(?:is not valid|is valid)'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['is valid']

    >>> tests[1]
    ['is valid']

    >>> tests[2]
    ['is not valid']

    >>> tests[3]
    ['is not valid']

    >>> tests[4]
    ['is not valid']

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
