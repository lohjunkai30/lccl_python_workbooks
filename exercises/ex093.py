"""
Exercise 93: Center a String in the Terminal Window (Solved, 29 Lines)

Write a function that takes a string, s, as its first parameter, and the width of the
window in characters, w, as its second parameter. Your function will return a new
string that includes whatever leading spaces are needed so that s will be centered in
the window when the new string is printed. The new string should be constructed in
the following manner:
• If the length of s is greater than or equal to the width of the window, then s should
  be returned.
• If the length of s is less than the width of the window, then a string containing
  (w - len(s)) // 2 spaces followed by s should be returned.

Write a main program that demonstrates your function by displaying multiple
strings centered in the window.
"""


def center_string(string: str, width: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> center_string("A", 1)
    'A'

    >>> center_string("Hello", 10)
    '  Hello'

    >>> center_string("AAAAAAAAAA", 5)
    'AAAAAAAAAA'

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 93: Center a String in the Terminal Window
    ***************************************************************************
    Test or demonstrate your code here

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
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
