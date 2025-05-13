"""
Exercise 17: Heat Capacity (Solved, 23 Lines)

The amount of energy required to increase the temperature of one gram of a material
by one degree Celsius is the material’s specific heat capacity, C. The total amount
of energy, q, required to raise m grams of a material by ∆T degrees Celsius can be
computed using the formula:

    q =mC∆T

Write a program that reads the mass of some water and the temperature change from
the user. Your program should display the total amount of energy that must be added
or removed to achieve the desired temperature change.
1.6

    Hint: The specific heat capacity of water is 4.186 Jg◦C . Because water has a
    density of 1.0 grams per milliliter, you can use grams and milliliters inter-
    changeably in this exercise.

Extend your program so that it also computes the cost of heating the water. Elec-
tricity is normally billed using units of kilowatt hours rather than Joules.

In this exercise, you should assume that electricity costs 8.9 cents per kilowatt hour.
Use your program to compute the cost of boiling the water needed for a cup of coffee.

    Hint: You will need to look up the factor for converting between Joules and
    kilowatt hours to complete the last part of this exercise.
"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 17: Heat Capacity
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['1234.0', '80.0']
    >>> batch_size = 2
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> sorted(tests[0])
    ['1.0', '413241.9']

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
