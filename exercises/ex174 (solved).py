"""
Exercise 174: Greatest Common Divisor

Euclid was a Greek mathematician who lived approximately 2,300 years ago. His
algorithm for computing the greatest common divisor of two positive integers, a and
b, is both efficient and recursive. It is outlined below:

If b is 0 then
    Return a
Else
    Set c equal to the remainder when a is divided by b
Return the greatest common divisor of b and c

Write a program that implements Euclid’s algorithm and uses it to determine the
greatest common divisor of two integers entered by the user. Test your program with
some very large integers. The result will be computed quickly, even for huge numbers
consisting of hundreds of digits, because Euclid’s algorithm is extremely efficient.
"""


def gcd(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> gcd(48, 18)
    6
    >>> gcd(101, 103)
    1
    >>> gcd(56, 98)
    14

    """
    # TODO: Your code below
    if b == 0:
        return a
    else:
        c = a%b
        return(gcd(b, c))


def main():
    r"""
    ***************************************************************************
    Exercise 174: Greatest Common Divisor
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    a = int(input())
    b = int(input())
    print(gcd(a,b))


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
