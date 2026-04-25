"""
Exercise 67: Compute the Perimeter of a Polygon

Write a program that computes the perimeter of a polygon. Begin by reading the
x and y coordinates for the first point on the perimeter of the polygon from the
user. Then continue reading pairs of values until the user enters a blank line for the
x-coordinate. Each time you read an additional coordinate you should compute the
distance to the previous point and add it to the perimeter. When a blank line is entered
for the x-coordinate your program should add the distance from the last point back
to the first point to the perimeter. Then the perimeter should be displayed.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 67: Compute the Perimeter of a Polygon
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['0', '0', '1', '0', '0', '1', '']
    >>> batch_size = 7
    >>> regex = REGEX_FLOAT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['3.414213562373095']

    """
    # TODO: Your code below
    import math
    perimeter = 0
    x_coord = int(input("Enter the first x-coordinate: "))
    y_coord = int(input("Enter the first y-coordinate: "))
    first_pair = [x_coord, y_coord]
    next_coord = [x_coord, y_coord]
    while True:
        try:
            x_coord = int(input("Enter the next x-coordinate (blank to quit): "))
        except ValueError as e:
            perimeter += abs(
                math.sqrt(
                    (next_coord[1] - first_pair[1]) ** 2
                    + (next_coord[0] - first_pair[0]) ** 2
                )
            )
            print(f"Your total perimeter is {perimeter} !")
            break
        y_coord = int(input("Enter the next y-coordinate: "))
        perimeter += abs(
            math.sqrt((y_coord - next_coord[1]) ** 2 + (x_coord - next_coord[0]) ** 2)
        )
        next_coord = [x_coord, y_coord]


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
