"""
Exercise 177: Roman Numerals

As the name implies, Roman numerals were developed in ancient Rome. Even after
the Roman empire fell, its numerals continued to be widely used in Europe until the
late middle ages, and its numerals are still used in limited circumstances today.
Roman numerals are constructed from the letters M, D, C, L, X, V and I which
represent 1000, 500, 100, 50, 10, 5 and 1 respectively. The numerals are generally
written from largest value to smallest value. When this occurs the value of the number
is the sum of the values of all of its numerals. If a smaller value precedes a larger
value then the smaller value is subtracted from the larger value that it immediately
precedes, and that difference is added to the value of the number.

Create a recursive function that converts a Roman numeral to an integer. Your
function should process one or two characters at the beginning of the string, and
then call itself recursively on all of the unprocessed characters. Use an empty string,
which has the value 0, for the base case. In addition, write a main program that reads
a Roman numeral from the user and displays its value. You can assume that the value
entered by the user is valid. Your program does not need to do any error checking.
"""

romans = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000


}

def roman_to_int(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> roman_to_int('XII')
    12

    >>> roman_to_int('IV')
    4

    >>> roman_to_int('MCMXCIV')
    1994

    """
    # TODO: Your code below
    letter = a[0]
    if a[1:] == "":
        return romans[a[0]]
    else:
        if romans[a[0]] < romans[a[1]]:
            return roman_to_int(a[1:]) - romans[a[0]]
        else:
            return roman_to_int(a[1:]) + romans[a[0]]


def main():
    r"""
    ***************************************************************************
    Exercise 177: Roman Numerals
    ***************************************************************************
    Test or demonstrate your code below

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
