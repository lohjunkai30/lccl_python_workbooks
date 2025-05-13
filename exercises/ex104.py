"""
Exercise 104: Hexadecimal and Decimal Digits (41 Lines)

Write two functions, hex_to_int and int_to_hex, that convert between hexadecimal
digits (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E and F) and decimal (base 10) integers.
The hex_to_int function is responsible for converting a string containing a single
hexadecimal digit to a base 10 integer, while the int_to_hex function is responsible
for converting an integer between 0 and 15 to a single hexadecimal digit. Each
function will take the value to convert as its only parameter and return the converted
value as its only result. Ensure that the hex_to_int function works correctly for both
uppercase and lowercase letters. Your functions should display a meaningful error
message and end the program if the parameter’s value is outside of the expected
range.

"""


def hex_to_int(hex_digit: str) -> int:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> hex_to_int('A')
    10
    >>> hex_to_int('f')
    15
    >>> hex_to_int('0')
    0
    >>> hex_to_int('G')
    Traceback (most recent call last):
        ...
    ValueError: Invalid hexadecimal digit: G
    """
    # TODO: Your code below
    ...


def int_to_hex(decimal: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> int_to_hex(10)
    'A'
    >>> int_to_hex(15)
    'F'
    >>> int_to_hex(0)
    '0'
    >>> int_to_hex(16)
    Traceback (most recent call last):
        ...
    ValueError: Invalid integer value: 16
    """
    # TODO: Your code below
    ...


def main():
    """
    ***************************************************************************
    Exercise 104: Hexadecimal and Decimal Digits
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
