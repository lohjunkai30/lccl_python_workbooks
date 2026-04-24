"""
Exercise 38: Name That Shape

Write a program that determines the name of a shape from its number of sides. Read
the number of sides from the user and then report the appropriate name as part of
a meaningful message. Your program should support shapes with anywhere from 3
up to (and including) 10 sides. If a number of sides outside of this range is entered
then your program should display an appropriate error message.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 38: Name That Shape
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']
    >>> batch_size = 1
    >>> regex = r'\w+gon|triangle|quadrilateral|unsupported'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['unsupported']

    >>> tests[1]
    ['unsupported']

    >>> tests[2]
    ['triangle']

    >>> tests[3]
    ['quadrilateral']

    >>> tests[4]
    ['pentagon']

    >>> tests[5]
    ['hexagon']

    >>> tests[6]
    ['heptagon']

    >>> tests[7]
    ['octagon']

    >>> tests[8]
    ['nonagon']

    >>> tests[9]
    ['decagon']

    >>> tests[10]
    ['unsupported']

    """
    # TODO: Your code below
    num_sides = int(input("Input the shape's number of sides: "))
    if num_sides == 3:
        print("The shape is a triangle")
    elif num_sides == 4:
        print("The shape is a quadrilateral")
    elif num_sides == 5:
        print("The shape is a pentagon")
    elif num_sides == 6:
        print("The shape is a hexagon")
    elif num_sides == 7:
        print("The shape is a heptagon")
    elif num_sides == 8:
        print("The shape is an octagon")
    elif num_sides == 9:
        print("The shape is a nonagon")
    elif num_sides == 10:
        print("The shape is a decagon")
    else:
        print("unsupported")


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
