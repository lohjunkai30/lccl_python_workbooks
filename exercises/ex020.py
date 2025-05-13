"""
Exercise 20: Ideal Gas Law

The ideal gas law is a mathematical approximation of the behavior of gasses as
pressure, volume and temperature change. It is usually stated as:
PV =nRT
where P is the pressure in Pascals, V is the volume in liters, n is the amount of
substance in moles, R is the ideal gas constant, equal to 8.314 Jmol K , and T is the
temperature in degrees Kelvin.

Write a program that computes the amount of gas in moles when the user supplies
the pressure, volume and temperature. Test your program by determining the number
of moles of gas in a SCUBA tank. A typical SCUBA tank holds 12 liters of gas at
a pressure of 20,000,000 Pascals (approximately 3,000 PSI). Room temperature is
approximately 20 degrees Celsius or 68 degrees Fahrenheit.

    Hint: A temperature is converted from Celsius to Kelvin by adding 273.15
    to it. To convert a temperature from Fahrenheit to Kelvin, deduct 32 from it,
    multiply it by 59 and then add 273.15 to it.

"""


def main():
    r"""
    ***************************************************************************
    Exercise 20: Ideal Gas Law
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['20000000.0', '12.0', '20.0']
    >>> batch_size = 3
    >>> regex = REGEX_FLOAT_1DP
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['98471.6']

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
