"""
Exercise 95: Capitalize It (Solved, 68 Lines)

Many people do not use capital letters correctly, especially when typing on small
devices like smartphones. To help address this situation, you will create a function
that takes a string as its only parameter and returns a new copy of the string that has
been correctly capitalized. In particular, your function must:
• Capitalize the first non-space character in the string,
• Capitalize the first non-space character after a period, exclamation mark, or
  question mark, and
• Capitalize a lowercase “i” if it is preceded by a space and followed by a space,
  period, exclamation mark, question mark, or apostrophe.

Include a main program that reads a string from the user, capitalizes it using
your function, and displays the result.
"""


def capitalize(string: str) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> capitalize('')
    ''

    >>> capitalize('hello world!')
    'Hello world!'

    >>> capitalize('python is snake!')
    'Python is snake!'

    >>> capitalize('aiken Dueet loves python. it is his favorite snake!')
    'Aiken Dueet loves python. It is his favorite snake!'

    >>> capitalize("What time do i have to be there? what's the address? this time i'll try to be on time!")
    "What time do I have to be there? What's the address? This time I'll try to be on time!"

    >>> capitalize("i'm not arguing, i'm just explaining why i'm right.")
    "I'm not arguing, I'm just explaining why I'm right."

    >>> capitalize('404 grammar not found i i i i')
    '404 grammar not found I I I I'

    >>> capitalize('"never put off till tomorrow what you can do the day after tomorrow just as well." - Mark Twain')
    '"Never put off till tomorrow what you can do the day after tomorrow just as well." - Mark Twain'

    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 95: Capitalize It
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
