"""
Exercise 50: Richter Scale

This program classifies earthquake magnitudes based on the Richter scale:

Magnitude          Descriptor
-------------------------------------
Less than 2.0           Micro
2.0 to less than 3.0    Very Minor
3.0 to less than 4.0    Minor
4.0 to less than 5.0    Light
5.0 to less than 6.0    Moderate
6.0 to less than 7.0    Strong
7.0 to less than 8.0    Major
8.0 to less than 10.0   Great
10.0 or more            Meteoric

It reads a magnitude from the user and displays the appropriate descriptor.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 50: Richter Scale
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1.0', '2.0', '3.0', '4.0', '5.0', '6.0', '7.0', '8.0', '10.0', '11.0']
    >>> batch_size = 1
    >>> regex = r'micro|very minor|minor|light|moderate|strong|major|great|meteoric'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['micro']

    >>> tests[1]
    ['very minor']

    >>> tests[2]
    ['minor']

    >>> tests[3]
    ['light']

    >>> tests[4]
    ['moderate']

    >>> tests[5]
    ['strong']

    >>> tests[6]
    ['major']

    >>> tests[7]
    ['great']

    >>> tests[8]
    ['meteoric']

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
