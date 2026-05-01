"""
Exercise 179: Recursive Square Root

Exercise 74 explored how iteration can be used to compute the square root of a
number. In that exercise a better approximation of the square root was generated with
each additional loop iteration. In this exercise you will use the same approximation
strategy, but you will use recursion instead of a loop.
Create a square root function with two parameters. The first parameter, n, will
be the number for which the square root is being computed. The second parameter,
guess, will be the current guess for the square root. The guess parameter should have
a default value of 1.0. Do not provide a default value for the first parameter.
Your square root function will be recursive. The base case occurs when guess^2 is
within 10^−12 of n. In this case your function should return guess because it is close
enough to the square root of n. Otherwise your function should return the result of
calling itself recursively with n as the first parameter and (guess + n/guess) / 2 as the second
parameter.
Write a main program that demonstrate your square root function by computing
the square root of several different values. When you call your square root function
from the main program you should only pass one parameter to it so that the default
value is used for guess.
"""


def square_root(a, b=1.0):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> round(square_root(4), 12)
    2.0

    >>> round(square_root(9), 12)
    3.0

    >>> round(square_root(2), 12)
    1.414213562373

    """
    # TODO: Your code below
    if abs((b**2) - a) <= 1e-12:
        return b
    else:
        return square_root(a, (b+(a/b))/2)



def main():
    r"""
    ***************************************************************************
    Exercise 179: Recursive Square Root
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    print(square_root(int(input())))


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
