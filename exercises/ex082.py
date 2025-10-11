"""
Exercise 82: Decimal to Binary

Write a program that converts a decimal (base 10) number to binary (base 2). Read the
decimal number from the user as an integer and then use the division algorithm shown
below to perform the conversion. When the algorithm completes, result contains the
binary representation of the number. Display the result, along with an appropriate
message.

Let result be an empty string
Let q represent the number to convert
repeat
    Set r equal to the remainder when q is divided by 2
    Convert r to a string and add it to the beginning of result
    Divide q by 2, discarding any remainder, and store the result back into q
until q is 0

"""


def main():
    r"""
    ***************************************************************************
    Exercise 82: Decimal to Binary
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10', '42', '255']
    >>> batch_size = 1
    >>> regex = REGEX_BINARY
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['1010']

    >>> tests[1]
    ['101010']

    >>> tests[2]
    ['11111111']

    """

    result = ""
    q = int(input("Enter an integer: "))

    while q != 0:
        r = q % 2
        result = str(r) + result
        q = q // 2

    print(f"The binary representation is: {result}")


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
