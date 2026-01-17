"""
Exercise 57: Cell Phone Bill

A particular cell phone plan includes 50 minutes of air time and 50 text messages
for $15.00 a month. Each additional minute of air time costs $0.25, while additional
text messages cost $0.15 each. All cell phone bills include an additional charge of
$0.44 to support 911 call centers, and the entire bill (including the 911 charge) is
subject to 5 percent sales tax.

Write a program that reads the number of minutes and text messages used in a
month from the user. Display the base charge, additional minutes charge (if any),
additional text message charge (if any), the 911 fee, tax, and total bill amount. Only
display the additional minute and text message charges if the user incurred costs in
these categories. Ensure that all of the charges are displayed using 2 decimal places.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 57: Cell Phone Bill
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['30', '20', '60', '70']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_DOLLAR
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> sorted(tests[0])
    ['$0.44', '$0.77', '$15.00', '$16.21']

    >>> sorted(tests[1])
    ['$0.44', '$1.05', '$15.00', '$2.50', '$21.99', '$3.00']

    """
    # TODO: Your code below:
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
