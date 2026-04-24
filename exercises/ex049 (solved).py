"""
Exercise 49: Chinese Zodiac

The Chinese zodiac assigns animals to years in a 12-year cycle. This program determines
the Chinese zodiac sign for any given year greater than or equal to zero.

Zodiac Cycle:
Year    Animal
2000    Dragon
2001    Snake
2002    Horse
2003    Sheep
2004    Monkey
2005    Rooster
2006    Dog
2007    Pig
2008    Rat
2009    Ox
2010    Tiger
2011    Hare
"""


def main():
    r"""
    ***************************************************************************
    Exercise 49: Chinese Zodiac
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['2000', '2001', '2002', '2003', '2004', '2005', '2006', '2007', '2008', '2009', '2010', '2011', '2012']
    >>> batch_size = 1
    >>> regex = r'rat|ox|tiger|hare|dragon|snake|horse|sheep|monkey|rooster|dog|pig'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['dragon']

    >>> tests[1]
    ['snake']

    >>> tests[2]
    ['horse']

    >>> tests[3]
    ['sheep']

    >>> tests[4]
    ['monkey']

    >>> tests[5]
    ['rooster']

    >>> tests[6]
    ['dog']

    >>> tests[7]
    ['pig']

    >>> tests[8]
    ['rat']

    >>> tests[9]
    ['ox']

    >>> tests[10]
    ['tiger']

    >>> tests[11]
    ['hare']

    >>> tests[12]
    ['dragon']

    """
    # TODO: Your code below
    year = int(input("Input your birth year: "))
    if abs(year - 2000) % 12 == 0:
        print("Your animal is the Dragon")
    elif abs(year - 2001) % 12 == 0:
        print("Your animal is the Snake")
    elif abs(year - 2002) % 12 == 0:
        print("Your animal is the Horse")
    elif abs(year - 2003) % 12 == 0:
        print("Your animal is the Sheep")
    elif abs(year - 2004) % 12 == 0:
        print("Your animal is the Monkey")
    elif abs(year - 2005) % 12 == 0:
        print("Your animal is the Rooster")
    elif abs(year - 2006) % 12 == 0:
        print("Your animal is the Dog")
    elif abs(year - 2007) % 12 == 0:
        print("Your animal is the Pig")
    elif abs(year - 2008) % 12 == 0:
        print("Your animal is the Rat")
    elif abs(year - 2009) % 12 == 0:
        print("Your animal is the Ox")
    elif abs(year - 2010) % 12 == 0:
        print("Your animal is the Tiger")
    elif abs(year - 2011) % 12 == 0:
        print("Your animal is the Hare")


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
