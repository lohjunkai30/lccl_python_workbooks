"""
Exercise 12: Distance Between Two Points on Earth (27 Lines)

The surface of the Earth is curved, and the distance between degrees of longitude
varies with latitude. As a result, finding the distance between two points on the surface
of the Earth is more complicated than simply using the Pythagorean theorem.

Let (t1,g1) and (t2,g2)be the latitude and longitude of two points on the Earth's
surface. The distance between these points, following the surface of the Earth, in
kilometers is:

    distance = 6371.01 * arccos(sin(t1)*sin(t2)+cos(t1)*cos(t2)*cos(g1 -g2))

    The value 6371.01 in the previous equation wasn't selected at random. It is the
    average radius of the Earth in kilometers.

Create a program that allows the user to enter the latitude and longitude of two
points on the Earth in degrees. Your program should display the distance between
the points, following the surface of the earth, in kilometers.

    Hint: Python's trigonometric functions operate in radians. As a result, you will
    need to convert the user's input from degrees to radians before computing the
    distance with the formula discussed previously. The math module contains a
    function named radians which converts from degrees to radians.
"""

from math import sin, cos, acos, radians


def main():
    r"""
    ***************************************************************************
    Exercise 12: Distance Between Two Points on Earth
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['50.0', '5.0', '58.0', '3.0']
    >>> batch_size = 4
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['899.0']

    ***************************************************************************
    Your program should accept inputs in the following order: t1, g1, t2, g2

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
