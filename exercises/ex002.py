"""
Exercise 2: Hello (9 Lines)

Write a program that asks the user to enter his or her name. The program should
respond with a message that says hello to the user, using his or her name
"""


def main():
    r"""
    ***************************************************************************
    Exercise 2: Greetings
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['World!', 'John Doe']
    >>> batch_size = 1
    >>> regex = REGEX_STR_ANY
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> print(outputs[0])
    Hello, World!
    >>> print(outputs[1])
    Hello, John Doe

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
