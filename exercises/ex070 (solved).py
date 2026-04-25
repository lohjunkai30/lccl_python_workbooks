"""
Exercise 70: Parity Bits

A parity bit is a simple mechanism for detecting errors in data transmitted over an
unreliable connection such as a telephone line. The basic idea is that an additional bit
is transmitted after each group of 8 bits so that a single bit error in the transmission
can be detected.

Parity bits can be computed for either even parity or odd parity. If even parity
is selected then the parity bit that is transmitted is chosen so that the total number
of one bits transmitted (8 bits of data plus the parity bit) is even. When odd parity
is selected the parity bit is chosen so that the total number of one bits transmitted
is odd.

Write a program that computes the parity bit for groups of 8 bits entered by the
user using even parity. Your program should read strings containing 8 bits until the
user enters a blank line. After each string is entered by the user your program should
display a clear message indicating whether the parity bit should be 0 or 1. Display
an appropriate error message if the user enters something other than 8 bits.

For example (for even parity bit):
    - '1110000': There are 3 '1' which is odd. Hence, the parity bit is added '1'
    to make the it even: '1110000' -> '11100001'

    - '1111000': There are 4 '1' which is even. Hence, the parity bit is added '0'
    to keep it even: '1111000' -> '11110000'

"""


def main():
    r"""
    ***************************************************************************
    Exercise 70: Parity Bits
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10101000', '11111111', '1000001', '1000001a', '']
    >>> batch_size = 5
    >>> regex = r'\d|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['1', '0', 'invalid', 'invalid']

    **************************************************************************
    Create your program for even parity

    """
    # TODO: Your code below
    for i in range(5):
        bit = str(input())
        if len(bit) != 8:
            if len(bit) == 0:
                return
            else:
                print("invalid")
        elif any(char.isalpha() for char in bit):
            print("invalid")
        else:
            num_1 = bit.count("1")
            if num_1%2 == 0:
                print('0')
            else:
                print('1')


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
