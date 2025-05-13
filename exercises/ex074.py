"""
Exercise 74: Square Root

Write a program that implements Newton’s method to compute and display the
square root of a number, x, entered by the user. The algorithm for Newton’s method
follows:

- Read x from the user.
- Initialize guess to x/2.
- While guess is not good enough do:
  - Update guess to be the average of guess and x/guess.

When this algorithm completes, guess contains an approximation of the square
root of x. The quality of the approximation depends on how you define “good
enough”. In the author’s solution, guess was considered good enough when the
absolute value of the difference between guess ∗ guess and x was less than or equal
to 10−12.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 74: Square Root
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['4', '25', '99']
    >>> batch_size = 1
    >>> regex = REGEX_FLOAT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['2.0']

    >>> tests[1]
    ['5.0']

    >>> tests[2]
    ['9.9498743710662']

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
