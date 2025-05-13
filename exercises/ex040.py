"""
Exercise 40: Sound Levels

The following table lists the sound level in decibels for several common noises.

    Noise           Decibel Level
    Jackhammer      130 dB
    Gas Lawnmower   106 dB
    Alarm Clock      70 dB
    Quiet Room       40 dB

Write a program that reads a sound level in decibels from the user. If the user
enters a decibel level that matches one of the noises in the table then your program
should display a message containing only that noise. If the user enters a number
of decibels between the noises listed then your program should display a message
indicating which noises the value is between. Ensure that your program also generates
reasonable output for a value smaller than the quietest noise in the table, and for a
value larger than the loudest noise in the table.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 40: Sound Levels
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['135', '130', '120', '106', '100', '70', '50', '40', '20']
    >>> batch_size = 1
    >>> regex = r'louder than a jackhammer|equal to a jackhammer|between a gas lawnmower and a jackhammer|equal to a gas lawnmower|between an alarm clock and a gas lawnmower|equal to an alarm clock|between a quiet room and an alarm clock|equal to a quiet room|quieter than a quiet room'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['louder than a jackhammer']

    >>> tests[1]
    ['equal to a jackhammer']

    >>> tests[2]
    ['between a gas lawnmower and a jackhammer']

    >>> tests[3]
    ['equal to a gas lawnmower']

    >>> tests[4]
    ['between an alarm clock and a gas lawnmower']

    >>> tests[5]
    ['equal to an alarm clock']

    >>> tests[6]
    ['between a quiet room and an alarm clock']

    >>> tests[7]
    ['equal to a quiet room']

    >>> tests[8]
    ['quieter than a quiet room']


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
