"""
Exercise 103: Random Good Password

Using your solutions to Exercises 100 and 102, write a program that generates a
random good password and displays it. Count and display the number of attempts
that were needed before a good password was generated. Structure your solution so
that it imports the functions you wrote previously and then calls them from a function
named main in the file that you create for this exercise.
"""

from ex100 import generate_random_password
from ex102 import is_strong_password


def main():
    """
    ***************************************************************************
    Exercise 103: Random Good Password
    ***************************************************************************
    Test or demonstrate your code here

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
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
