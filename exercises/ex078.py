"""
Exercise 78: The Collatz Conjecture

Consider a sequence of integers that is constructed in the following manner:
- Start with any positive integer as the only term in the sequence.
- While the last term in the sequence is not equal to 1 do:
    - If the last term is even then
        - Add another term to the sequence by dividing the last term by 2 using floor division.
    - Else
        - Add another term to the sequence by multiplying the last term by 3 and adding 1.

The Collatz conjecture states that this sequence will eventually end with one when
it begins with any positive integer. Although this conjecture has never been proved,
it appears to be true.

Create a program that reads an integer, n, from the user and reports all of the
values in the sequence starting with n and ending with one. Your program should
allow the user to continue entering new n values (and your program should continue
displaying the sequences) until the user enters a value for n that is less than or equal
to zero.

The Collatz conjecture is an example of an open problem in mathematics.
While many people have tried to prove that it is true, no one has been able to
do so. Information on other open problems in mathematics can be found on
the Internet.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 78: The Collatz Conjecture
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['6', '3', '0']
    >>> batch_size = 3
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0][0:9]
    ['6', '3', '10', '5', '16', '8', '4', '2', '1']

    >>> tests[0][9:]
    ['3', '10', '5', '16', '8', '4', '2', '1']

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
