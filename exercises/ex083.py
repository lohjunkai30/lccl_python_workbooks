"""
Exercise 83: Maximum Integer

This exercise examines the process of identifying the maximum value in a collection
of integers. Each of the integers will be randomly selected from the numbers between
1 and 100. The collection of integers may contain duplicate values, and some of the
integers between 1 and 100 may not be present.

Take a moment and think about how you would solve this problem on paper. Many
people would check each integer in sequence and ask themself if the number that
they are currently considering is larger than the largest number that they have seen
previously. If it is, then they forget the previous maximum number and remember
the current number as the new maximum number. This is a reasonable approach,
and will result in the correct answer when the process is performed carefully. If you
were performing this task, how many times would you expect to need to update the
maximum value and remember a new number?

While we can answer the question posed at the end of the previous paragraph
using probability theory, we are going to explore it by simulating the situation. Create
a program that begins by selecting a random integer between 1 and 100. Save this
integer as the maximum number encountered so far. After the initial integer has been
selected, generate 99 additional random integers between 1 and 100. Check each
integer as it is generated to see if it is larger than the maximum number encountered
so far. If it is then your program should update the maximum number encountered
and count the fact that you performed an update. Display each integer after you gen-
erate it. Include a notation with those integers which represent a new maximum.

After you have displayed 100 integers your program should display the maximum
value encountered, along with the number of times the maximum value was updated
during the process. Run your program several times. Is the number of updates
performed on the maximum value what you expected?
"""

import random


def main():
    r"""
    ***************************************************************************
    Exercise 83: Maximum Integer
    ***************************************************************************

    >>> from testing import *
    >>> inputs = [
    ...     62, 95, 37, 83, 18, 5, 25, 83, 99, 62, 10, 96, 10, 18, 85,
    ...     33, 34, 46, 8, 88, 32, 47, 64, 13, 90, 62, 82, 35, 57, 37,
    ...     29, 56, 77, 95, 25, 11, 20, 97, 47, 7, 99, 50, 51, 95, 4, 15,
    ...     19, 32, 7, 16, 29, 39, 51, 12, 19, 22, 20, 42, 6, 69, 46, 4,
    ...     43, 10, 38, 11, 26, 55, 45, 93, 91, 47, 65, 6, 5, 39, 37,
    ...     93, 91, 87, 40, 31, 93, 63, 97, 76, 7, 80, 58, 65, 85, 78,
    ...     46, 59, 43, 73, 69, 96, 68, 82
    ... ]
    >>> batch_size = 100
    >>> regex = REGEX_STR_ANY
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex, 'random.randint')

    **************************************************************************

    >>> print(outputs[0])  # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
    62 <== Update
    95 <== Update
    37
    ...
    The maximum value found was 99
    The maximum value was updated 3 times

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
