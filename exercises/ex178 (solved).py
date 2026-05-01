"""
Exercise 178: Recursive Palindrome

The notion of a palindrome was introduced previously in Exercise 75. In this exercise
you will write a recursive function that determines whether or not a string is a
palindrome. The empty string is a palindrome, as is any string containing only one
character. Any longer string is a palindrome if its first and last characters match, and
if the string formed by removing the first and last characters is also a palindrome.
Write a main program that reads a string from the user and uses your recursive
function to determine whether or not it is a palindrome. Then your program should
display an appropriate message for the user.
"""


def is_palindrome(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> is_palindrome('abac')
    False

    >>> is_palindrome('abba')
    True

    >>> is_palindrome('a')
    True

    >>> is_palindrome('')
    True

    """
    # TODO: Your code below
    if a == "":
        return True
    elif len(a) == 1:
        return True
    else:
        if a[0] == a[-1]:
            return is_palindrome(a[1:-1])
        else:
            return False


def main():
    r"""
    ***************************************************************************
    Exercise 178: Recursive Palindrome
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    print(is_palindrome(str(input())))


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
