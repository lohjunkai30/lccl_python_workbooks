"""
Exercise 63: Average (26 Lines)

In this exercise you will create a program that computes the average of a collection
of values entered by the user. The user will enter 0 as a sentinel value to indicate
that no further values will be provided. Your program should display an appropriate
error message if the first value entered by the user is 0.
Hint: Because the 0 marks the end of the input it should not be included in the
average.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 63: Average (26 Lines)
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10', '20', '0', '0', '0', '0']
    >>> batch_size = 3
    >>> regex = f'{REGEX_FLOAT_1DP}|error'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['15.0']

    >>> tests[1]
    ['error']

    """
    # TODO: Your code below
    not_zero = True
    total_sum = 0
    count = 0
    while not_zero:
        num = int(
            input(
                "Please input a number. Input 0 if you want to indicate end of values provided: "
            )
        )
        if num == 0 and count == 0:
            print("Error! Do not input 0 as your first number!")
            return
        elif num == 0 and count != 0:
            print(f"Your average is {total_sum/count}")
            not_zero = False
        else:
            total_sum += num
            count += 1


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
