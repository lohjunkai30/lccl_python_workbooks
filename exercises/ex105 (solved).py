"""
Exercise 105: Arbitrary Base Conversions

Write a program that allows the user to convert a number from one base to another.
Your program should support bases between 2 and 16 for both the input number and
the result number. If the user chooses a base outside of this range then an appropriate
error message should be displayed and the program should exit. Divide your program
into several functions, including a function that converts from an arbitrary base to
base 10, a function that converts from base 10 to an arbitrary base, and a main
program that reads the bases and input number from the user. You may find your
solutions to Exercises 81, 82 and 104 helpful when completing this exercise.
"""

# Python function naming guide
# 1) Descriptive and Specific: name should convey what the function does clearly.
# 2) Indicate Action: Start function names with a verb to indicate action or behavior
#       - get
#       - calculate
#       - generate
#       - is (for boolean)
#       - has (for boolean)
#       - ...
# 3) Snake Case: Follow Python's naming conventions for functions: lowercase letters with words separated by underscores
#       - snake_case
# 4) Avoid Single-Letter or Abbreviated Names/parameters:
#       -  Bad: def calc(x, y):
#       -  Better: def calculate_area(length, width):
# 5) Use type hints
#       -  Good: def calculate_area(length: float, width: float) -> float:
#
# Examples: See ex085-095 for some examples
# Shortcut: press CTRL-H (COMMAND-H) for find and replace in vscode


def convert_to_dec(value: str, base: int) -> int:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> convert_to_dec('1010', 2)
    10

    >>> convert_to_dec('A', 16)
    10

    >>> convert_to_dec('FFFF', 16)
    65535

    >>> convert_to_dec('G', 16)
    Traceback (most recent call last):
        ...
    ValueError: Invalid character in number for base 16: G

    >>> convert_to_dec('1010', 20)
    Traceback (most recent call last):
        ...
    ValueError: Base 20 is outside the supported range (2-16).

    """
    # TODO: Your code below
    if base > 16 or base < 2:
        raise ValueError(
            f"Base {base} is outside the supported range (2-16)."
        )
    alphabet = {'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15}
    string = list(value)
    result = 0
    for i in range(len(string)):
        if string[i].isalpha():
            if string[i].upper() in alphabet:
                to_add = alphabet[string[i].upper()]
            else:
                raise ValueError(f"Invalid character in number for base {base}: {string[i].upper()}")
        else:
            to_add = int(string[i])
        result = (result * base) + to_add
    return result


def convert_from_dec(value: int, base: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> convert_from_dec(10, 2)
    '1010'

    >>> convert_from_dec(10, 16)
    'A'

    >>> convert_from_dec(65535, 16)
    'FFFF'

    >>> convert_from_dec(10, 20)
    Traceback (most recent call last):
        ...
    ValueError: Base 20 is outside the supported range (2-16).

    >>> convert_from_dec(-1, 10)
    Traceback (most recent call last):
        ...
    ValueError: Value must be non-negative.
    """
    # TODO: Your code below
    if base > 16 or base < 2:
        raise ValueError(
            f"Base {base} is outside the supported range (2-16)."
        )
    if value < 0:
        raise ValueError(
            "Value must be non-negative."
        )
    alphabet = {10: "A", 11: "B", 12: "C", 13: "D", 14: "E", 15: "F"}
    result = []
    while value != 0:
        remainder = value % base
        if remainder in alphabet:
            remainder = alphabet[remainder]
        result.append(str(remainder))
        value //= base
    result = result[::-1]
    return "".join(result)


def convert_bases(value_in: str, base_in: int, base_out: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> convert_bases('10', 10, 10)
    '10'

    >>> convert_bases('1010', 2, 10)
    '10'

    >>> convert_bases('65535', 10, 16)
    'FFFF'

    >>> convert_bases('FFFF', 16, 10)
    '65535'

    >>> convert_bases('1111', 2, 16)
    'F'
    """
    # TODO: Your code below
    intermediate_result = convert_to_dec(value_in, base_in)
    final_result = convert_from_dec(intermediate_result, base_out)
    return final_result


def main():
    """
    ***************************************************************************
    Exercise 105: Arbitrary Base Conversions
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below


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
