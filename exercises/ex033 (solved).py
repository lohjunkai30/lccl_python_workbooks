"""
Exercise 33: Sort 3 Integers (Solved, 19 Lines)

Create a program that reads three integers from the user and displays them in sorted
order (from smallest to largest). Use the min and max functions to find the smallest
and largest values. The middle value can be found by computing the sum of all three
values, and then subtracting the minimum value and the maximum value.
"""

import textwrap


def main():
    r"""
    ***************************************************************************
    Exercise 33: Sort 3 Integers
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['9', '3', '7']
    >>> batch_size = 3
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['3', '7', '9']

    """
    # TODO: Your code below
    list_num = []
    for i in range(3):
        list_num.append(int(input()))
    a,b,c = list_num
    sum_of_num = a+b+c
    min_num = min(a,b,c)
    max_num = max(a,b,c)
    middle_num = sum_of_num - min_num - max_num
    final_list = [min_num, middle_num, max_num]
    print(min_num, middle_num, max_num)
    # print(f"The order of numbers is as such: {final_list}")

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
