"""
Exercise 181: Possible Change

Create a program that determines whether or not it is possible to construct a particular
total using a specific number of coins. For example, it is possible to have a total of
$1.00 using four coins if they are all quarters. However, there is no way to have a
total of $1.00 using 5 coins. Yet it is possible to have $1.00 using 6 coins by using
3 quarters, 2 dimes and a nickel. Similarly, a total of $1.25 can be formed using 5
coins or 8 coins, but a total of $1.25 cannot be formed using 4, 6 or 7 coins.
Your program should read both the dollar amount and the number of coins from
the user. Then it should display a clear message indicating whether or not the entered
dollar amount can be formed using the number of coins indicated. Assume the exis-
tence of quarters, dimes, nickels and pennies when completing this problem. Your
solution must use recursion. It cannot contain any loops.
quarter = 0.25, dime = 0.10, nickel = 0.05
"""

memo = {}
def possible_change(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> possible_change(100, 4)  # 4 quarters
    True

    >>> possible_change(100, 5)  # Not possible with 5 coins
    False

    >>> possible_change(100, 6)  # 3 quarters, 2 dimes, and 1 nickel
    True

    """
    # TODO: Your code below
    if a<=0 or b == 0:
        return False
    elif a/b == 25:
        return True
    elif a/b == 10:
        return True
    elif a/b == 5:
        return True
    elif a/b == 1:
        return True
    elif (a,b) in memo:
        return memo[(a,b)]
    else:
        path_1 = possible_change(a-25, b-1)
        path_2 = possible_change(a-10, b-1)
        path_3 = possible_change(a-5, b-1)
        result = max(path_1,path_2,path_3)
        memo[(a,b)] = result
        return result


def main():
    r"""
    ***************************************************************************
    Exercise 181: Possible Change
    ***************************************************************************
    Test or demonstrate your code below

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
