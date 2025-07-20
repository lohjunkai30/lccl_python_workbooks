"""
Exercise 5: Bottle Deposits (Solved, 15 Lines)

In many jurisdictions a small deposit is added to drink containers to encourage people
to recycle them. In one particular jurisdiction, drink containers holding one liter or
less have a $0.10 deposit, and drink containers holding more than one liter have a
$0.25 deposit.

Write a program that reads the number of containers of each size from the user.
Your program should continue by computing and displaying the refund that will be
received for returning those containers. Format the output so that it includes a dollar
sign and two digits to the right of the decimal point
"""


def main():
    r"""
    ***************************************************************************
    Exercise 5:  Bottle Deposit Refund
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['2', '3', '1', '1', '0', '0']
    >>> batch_size = 4
    >>> regex = REGEX_FLOAT_DOLLAR
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['$0.95', '$1.30']

    ****
    Your program should exit when user enter 0 for both small & large bottle.

    Ask for the number of small then large bottle first

    """
    # TODO: Your code below
    ...


if __name__ == "__main__":
    import doctest

    # Run doctests
    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} test(s) failed!")
    print("=" * 75)

    print("main():")
    main()
