"""
Exercise 62: Roulette Payouts

A roulette wheel has 38 spaces on it. Of these spaces, 18 are black, 18 are red, and two
are green. The green spaces are numbered 0 and 00. The red spaces are numbered 1,
3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34 and 36. The remaining integers
between 1 and 36 are used to number the black spaces.

Many different bets can be placed in roulette. We will only consider the following
subset of them in this exercise:
• Single number (1 to 36, 0, or 00)
• Red versus Black
• Odd versus Even (Note that 0 and 00 do not pay out for even)
• 1 to 18 versus 19 to 36

Write a program that simulates a spin of a roulette wheel by using Python’s
random number generator. Display the number that was selected and all of the bets
that must be paid. For example, if 13 is selected then your program should display:

The spin resulted in 13...
Pay 13
Pay Black
Pay Odd
Pay 1 to 18

If the simulation results in 0 or 00 then your program should display "Pay 0" or
"Pay 00" without any further output.
"""

import random


def main():
    r"""
    ***************************************************************************
    Exercise 62: Roulette Payouts
    ***************************************************************************

    >>> from testing import *
    >>> inputs = [-1, 0, 13, 18, 19, 34]
    >>> batch_size = 1
    >>> regex = r'pay(?: red| black| odd| even| 1 to 18| 19 to 36| \d+)'
    >>> stdout, results, tests = simulate_input(main, inputs, batch_size, regex, 'random.randint')

    **************************************************************************

    >>> tests[0]
    ['pay 00']

    >>> tests[1]
    ['pay 0']

    >>> tests[2]
    ['pay 13', 'pay black', 'pay odd', 'pay 1 to 18']

    >>> tests[3]
    ['pay 18', 'pay red', 'pay even', 'pay 1 to 18']

    >>> tests[4]
    ['pay 19', 'pay red', 'pay odd', 'pay 19 to 36']

    >>> tests[5]
    ['pay 34', 'pay red', 'pay even', 'pay 19 to 36']

    **************************************************************************
    Use random.randint(-1, 36) where -1 represents "00"

    """
    # TODO: Your code below
    import random
    # list_of_num = ["00", 0] + list(range(1, 37))
    red = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
    # num = random.choice(list_of_num)
    num = random.randint(-1, 36)
    # 1st bet
    if num == -1 :
        print(f"Pay 00")
        return
    elif num == 0:
        print(f"Pay 0")
        return
    print(f"Pay {num}")
    # 2nd bet
    if num in red:
        print(f"Pay Red")
    else:
        print(f"Pay Black")
    # 3rd bet
    if num % 2 == 0:
        print(f"Pay Even")
    else:
        print(f"Pay Odd")
    # 4th bet
    if num <= 18:
        print(f"Pay 1 to 18")
    else:
        print(f"Pay 19 to 36")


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
