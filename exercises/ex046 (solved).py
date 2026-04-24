"""
Exercise 46: What Color Is That Square?

Positions on a chessboard are identified by a letter and a number. The letter identifies
the column, while the number identifies the row, as shown below:

  +---+---+---+---+---+---+---+---+
8 |   | # |   | # |   | # |   | # |
  +---+---+---+---+---+---+---+---+
7 | # |   | # |   | # |   | # |   |
  +---+---+---+---+---+---+---+---+
6 |   | # |   | # |   | # |   | # |
  +---+---+---+---+---+---+---+---+
5 | # |   | # |   | # |   | # |   |
  +---+---+---+---+---+---+---+---+
4 |   | # |   | # |   | # |   | # |
  +---+---+---+---+---+---+---+---+
3 | # |   | # |   | # |   | # |   |
  +---+---+---+---+---+---+---+---+
2 |   | # |   | # |   | # |   | # |
  +---+---+---+---+---+---+---+---+
1 | # |   | # |   | # |   | # |   |
  +---+---+---+---+---+---+---+---+
    a   b   c   d   e   f   g   h

Squares marked with `#` are black; unmarked squares are white. This program determines
if a given square is black or white based on the chessboard position provided by the user.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 46: What Color Is That Square?
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['a1', 'd5', 'h8', 'c7', 'b2']
    >>> batch_size = 1
    >>> regex = r'black|white'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['black']

    >>> tests[1]
    ['white']

    >>> tests[2]
    ['black']

    >>> tests[3]
    ['black']

    >>> tests[4]
    ['black']

    """
    # TODO: Your code below
    square = str(input("Please input your chess square: "))
    char, num = square[0].lower(), square[1]
    num = int(num)
    if char in "aceg":
        if num % 2 != 0:
            print("The square is black!")
        else:
            print("The square is white!")
    else:
        if num % 2 != 0:
            print("The square is white!")
        else:
            print("The square is black!")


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
