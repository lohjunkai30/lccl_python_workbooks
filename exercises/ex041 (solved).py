"""
Exercise 41: Classifying Triangles

A triangle can be classified based on the lengths of its sides as equilateral, isosceles, or
scalene. All three sides of an equilateral triangle have the same length. An isosceles
triangle has two sides that are the same length, and a third side that is a different
length. If all of the sides have different lengths, then the triangle is scalene.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 41: Classifying Triangles
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['5.0', '5.0', '5.0'] + \
    ...          ['5.0', '5.0', '3.0'] + \
    ...          ['3.0', '4.0', '5.0']
    >>> batch_size = 3
    >>> regex = r'equilateral|isosceles|scalene'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['equilateral']

    >>> tests[1]
    ['isosceles']

    >>> tests[2]
    ['scalene']

    """
    # TODO: Your code below
    list_lengths = [float(input()) for i in range(3)]
    a,b,c = list_lengths
    if a == b and b == c:
        print("It is an equilateral triangle!")
    elif (
        a == b or b == c or a == c
    ):  # no need to worry about misflagging equilateral as it was a condition above
        print("It is an isosceles triangle!")
    else:
        print("It is a scalene triangle")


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
