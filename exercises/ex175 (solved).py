"""
Exercise 175: Recursive Decimal to Binary

In Exercise 82 you wrote a program that used a loop to convert a decimal number
to its binary representation. In this exercise you will perform the same task using
recursion.

Write a recursive function that converts a non-negative decimal number to binary.
Treat 0 and 1 as base cases which return a string containing the appropriate digit. For
all other positive integers, n, you should compute the next digit using the remainder
operator and then make a recursive call to compute the digits of n // 2. Finally, you
should concatenate the result of the recursive call (which will be a string) and the
next digit (which you will need to convert to a string) and return this string as the
result of the function.

Write a main program that uses your recursive function to convert a non-negative
integer entered by the user from decimal to binary. Your program should display an
appropriate error message if the user enters a negative value.
"""


def dec_to_binary(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> dec_to_binary(10)
    '1010'

    >>> dec_to_binary(0)
    '0'

    >>> dec_to_binary(1)
    '1'

    >>> dec_to_binary(255)
    '11111111'

    """
    # TODO: Your code below
    if a<2:
        return str(a)
    else:
        remainder = str(a%2)
        return dec_to_binary(a//2) + remainder


def main():
    r"""
    ***************************************************************************
    Exercise 175: Recursive Decimal to Binary
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    print(dec_to_binary(int(input())))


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
