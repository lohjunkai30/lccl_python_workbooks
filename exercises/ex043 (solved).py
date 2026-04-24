"""
Exercise 43: Frequency to Note

This program converts a frequency to the corresponding note's name, considering only
the notes listed in the table (C4, D4, E4, F4, G4, A4, B4). If the frequency is within one
Hertz of a note's frequency, the corresponding note name is displayed. Otherwise, it
reports that the frequency does not correspond to a known note.
"""

from math import isclose


def main():
    r"""
    ***************************************************************************
    Exercise 43: Frequency to Note
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['261.63', '293.66', '329.63', '349.23', '392', '440', '493.88', '200']
    >>> batch_size = 1
    >>> regex = r'[a-g]\d|unknown'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['c4']

    >>> tests[1]
    ['d4']

    >>> tests[2]
    ['e4']

    >>> tests[3]
    ['f4']

    >>> tests[4]
    ['g4']

    >>> tests[5]
    ['a4']

    >>> tests[6]
    ['b4']

    >>> tests[7]
    ['unknown']

    """
    # TODO: Your code below
    freq = float(input("Please input your freq: "))
    if 260.63 <= freq <= 262.63:
        print(f"The note of {freq} is C4")
    elif 292.66 <= freq <= 294.66:
        print(f"The note of {freq} is D4")
    elif 328.63 <= freq <= 330.63:
        print(f"The note of {freq} is E4")
    elif 348.23 <= freq <= 350.23:
        print(f"The note of {freq} is F4")
    elif 391.00 <= freq <= 393.00:
        print(f"The note of {freq} is G4")
    elif 439.00 <= freq <= 441.00:
        print(f"The note of {freq} is A4")
    elif 492.88 <= freq <= 494.88:
        print(f"The note of {freq} is B4")
    else: 
       print(f"The frequency {freq} is unknown")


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
