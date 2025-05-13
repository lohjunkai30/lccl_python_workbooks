"""
Exercise 75: Is a String a Palindrome?

A string is a palindrome if it is identical forward and backward. For example “anna”,
“civic”, “level” and “hannah” are all examples of palindromic words. Write a program
that reads a string from the user and uses a loop to determine whether or not it is a
palindrome. Display the result, including a meaningful output message.

Aibohphobia is the extreme or irrational fear of palindromes. This word was
constructed by prepending the -phobia suffix with its reverse, resulting in
a palindrome. Ailihphilia is the fondness for or love of palindromes. It was
constructed in the same manner from the -philia suffix.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 75: Is a String a Palindrome?
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['',  'hello', 'anna', 'civic', 'aibohphobia', 'level']
    >>> batch_size = 1
    >>> regex = r'not a palindrome|is a palindrome'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['is a palindrome']

    >>> tests[1]
    ['not a palindrome']

    >>> tests[2]
    ['is a palindrome']

    >>> tests[3]
    ['is a palindrome']

    >>> tests[4]
    ['is a palindrome']

    >>> tests[5]
    ['is a palindrome']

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
