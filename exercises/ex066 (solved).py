"""
Exercise 66: No More Pennies

February 4, 2013 was the last day that pennies were distributed by the Royal Canadian
Mint. Now that pennies have been phased out retailers must adjust totals so that they
are multiples of 5 cents when they are paid for with cash (credit card and debit card
transactions continue to be charged to the penny). While retailers have some freedom
in how they do this, most choose to round to the closest nickel.

Write a program that reads prices from the user until a blank line is entered.
Display the total cost of all the entered items on one line, followed by the amount
due if the customer pays with cash on a second line. The amount due for a cash
payment should be rounded to the nearest nickel.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 66: No More Pennies
    ***************************************************************************

    >>> from testing import *
    >>> inputs = [
    ...     '1.11', '',
    ...     '2.22', '',
    ...     '3.33', '',
    ...     '4.44', '',
    ...     '5.55', '',
    ...     '6.66', '',
    ...     '7.77', '',
    ...     '8.88', '',
    ...     '9.99', '',
    ... ]
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_DOLLAR
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)
    >>> stdout, outputs, tests2 = simulate_input(main, ['1.23', '4.56', ''], 3, regex)

    **************************************************************************

    >>> tests[0]
    ['$1.11', '$1.10']

    >>> tests[1]
    ['$2.22', '$2.20']

    >>> tests[2]
    ['$3.33', '$3.35']

    >>> tests[3]
    ['$4.44', '$4.45']

    >>> tests[4]
    ['$5.55', '$5.55']

    >>> tests[5]
    ['$6.66', '$6.65']

    >>> tests[6]
    ['$7.77', '$7.75']

    >>> tests[7]
    ['$8.88', '$8.90']

    >>> tests[8]
    ['$9.99', '$10.00']

    >>> tests2[0]
    ['$5.79', '$5.80']

    """
    # TODO: Your code below
    total_sum = 0
    while True:
        price = input("Please enter the prices of your items in dollars: ")
        if price == "":
            print(f"The totlal price you would have to pay with card is ${total_sum/100:.2f}")
            if total_sum % 5 <= 2.5:
                total_sum -= total_sum % 5
            else:
                total_sum += 5 - (total_sum % 5)
            print(
                f"The total price you would have to pay with cash is ${total_sum/100:.2f}!"
            )
            break
        else:
            penny_price = float(price) * 100
            total_sum += penny_price
            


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
