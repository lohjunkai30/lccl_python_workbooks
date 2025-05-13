"""
Exercise 1: Mailing Address (Solved, 9 Lines)

Create a program that displays your name and complete mailing address. The address
should be printed in the format that is normally used in the area where you live. Your
program does not need to read any input from the user.

"""


def main():
    r"""
    ***************************************************************************
    Exercise 1: Printing LCCL mailing address
    ***************************************************************************

    >>> main() # doctest: +REPORT_NDIFF
    LCCL Coding Academy
    583 Orchard Rd
    #13-01 Forum Office Tower
    Singapore 238884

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
