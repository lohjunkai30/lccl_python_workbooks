"""
Exercise 44: Faces on Money
(31 Lines)
It is common for images of a country’s previous leaders, or other individuals of his-
torical significance, to appear on its money. The individuals that appear on banknotes
in the United States are listed below.

Individual              Amount
---------------------------------
George Washington       $1
Thomas Jefferson        $2
Abraham Lincoln         $5
Alexander Hamilton      $10
Andrew Jackson          $20
Ulysses S. Grant        $50
Benjamin Franklin       $100

Write a program that begins by reading the denomination of a banknote from the
user. Then your program should display the name of the individual that appears on the
banknote of the entered amount. An appropriate error message should be displayed
if no such note exists.

While two-dollar banknotes are rarely seen in circulation in the United States,
they are legal tender that can be spent just like any other denomination. The
United States has also issued banknotes in denominations of $500, $1,000,
$5,000, and $10,000 for public use. However, high denomination banknotes
have not been printed since 1945 and were officially discontinued in 1969. As
a result, we will not consider them in this exercise.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 44: Faces on Money
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1', '2', '5', '10', '20', '50', '100', '3']
    >>> batch_size = 1
    >>> regex = r'george washington|thomas jefferson|abraham lincoln|alexander hamilton|andrew jackson|ulysses s. grant|benjamin franklin|unsupported'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['george washington']

    >>> tests[1]
    ['thomas jefferson']

    >>> tests[2]
    ['abraham lincoln']

    >>> tests[3]
    ['alexander hamilton']

    >>> tests[4]
    ['andrew jackson']

    >>> tests[5]
    ['ulysses s. grant']

    >>> tests[6]
    ['benjamin franklin']

    >>> tests[7]
    ['unsupported']

    """
    # TODO: Your code below
    denom = int(input("Please enter the denomination of the banknote: "))
    if denom == 1:
        print("George Washington")
    elif denom == 2:
        print("Thomas Jefferson")
    elif denom == 5:
        print("Abraham Lincoln")
    elif denom == 10:
        print("Alexander Hamilton")
    elif denom == 20:
        print("Andrew Jackson")
    elif denom == 50:
        print("Ulysses S. Grant")
    elif denom == 100:
        print("Benjamin Franklin")
    else:  # error handling is necessary
        print("Such denomination is unsupported")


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
