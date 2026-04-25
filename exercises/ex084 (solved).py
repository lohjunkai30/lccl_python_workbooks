"""
Exercise 84: Coin Flip Simulation

What’s the minimum number of times you have to flip a coin before you can have
three consecutive flips that result in the same outcome (either all three are heads or
all three are tails)? What’s the maximum number of flips that might be needed? How
many flips are needed on average? In this exercise we will explore these questions
by creating a program that simulates several series of coin flips.

Create a program that uses Python’s random number generator to simulate flipping
a coin several times. The simulated coin should be fair, meaning that the probability
of heads is equal to the probability of tails. Your program should flip simulated
coins until either 3 consecutive heads of 3 consecutive tails occur. Display an H each
time the outcome is heads, and a T each time the outcome is tails, with all of the
outcomes for one simulation on the same line. Then display the number of flips that
were needed to reach 3 consecutive occurrences of the same outcome. When your
program is run it should perform the simulation 10 times and report the average
number of flips needed.

Sample output:
H T T T (4 flips)
H H T T H T H T T H H T H T T H T T T (19 flips)
T T T (3 flips)
T H H H (4 flips)
H H H (3 flips)
T H T T H T H H T T H H T H T H H H (18 flips)
H T T H H H (6 flips)
T H T T T (5 flips)
T T H T T H T H T H H H (12 flips)
T H T T T (5 flips)
On average, 7.9 flips were needed.
"""

import random


def main():
    r"""
    ***************************************************************************
    Exercise 84: Coin Flip Simulation
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['']
    >>> batch_size = 1
    >>> regex = r'\((\d+) flips\)|on average, (\d+\.\d+) flips were needed'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> len(tests[0]) == 11
    True

    >>> float(tests[0][-1][1]) > 0
    True

    **************************************************************************
    Follow the output format given in the exercise exactly

    """
    # TODO: Your code below
    choice = ['H', 'T']
    total_sum = 0
    for i in range(10):
        last_flipped = 0
        count = 0
        num = 0
        while count < 3:
            result = random.choices(choice, weights = [0.5,0.5])
            print(  result[0], end = " ")
            if result == last_flipped:
                count +=1
            else:
                count = 0
            last_flipped = result
            num +=1
        total_sum += num
        print(f"({num} flips)", end = " ")
        print()
    print(f"On average, {total_sum/10} flips were needed")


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
