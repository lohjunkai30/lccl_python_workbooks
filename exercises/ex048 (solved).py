"""
Exercise 48: Birth Date to Astrological Sign

This program determines the zodiac sign based on the user's birth date.

Zodiac Sign       Date Range
-------------------------------------
Capricorn         December 22 to January 19
Aquarius          January 20 to February 18
Pisces            February 19 to March 20
Aries             March 21 to April 19
Taurus            April 20 to May 20
Gemini            May 21 to June 20
Cancer            June 21 to July 22
Leo               July 23 to August 22
Virgo             August 23 to September 22
Libra             September 23 to October 22
Scorpio           October 23 to November 21
Sagittarius       November 22 to December 21
"""


def main():
    r"""
    ***************************************************************************
    Exercise 48: Birth Date to Astrological Sign
    ***************************************************************************

    >>> from testing import *
    >>> inputs = [
    ...     'december', '22',
    ...     'january', '19',
    ...     'january', '20',
    ...     'february', '18',
    ...     'february', '19',
    ...     'march', '20',
    ...     'march', '21',
    ...     'april', '19',
    ...     'april', '20',
    ...     'may', '20',
    ...     'may', '21',
    ...     'june', '20',
    ...     'june', '21',
    ...     'july', '22',
    ...     'july', '23',
    ...     'august', '22',
    ...     'august', '23',
    ...     'september', '22',
    ...     'september', '23',
    ...     'october', '22',
    ...     'october', '23',
    ...     'november', '21',
    ...     'november', '22',
    ...     'december', '21'
    ... ]
    >>> batch_size = 2
    >>> regex = r'capricorn|aquarius|pisces|aries|taurus|gemini|cancer|leo|virgo|libra|scorpio|sagittarius'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['capricorn']

    >>> tests[1]
    ['capricorn']

    >>> tests[2]
    ['aquarius']

    >>> tests[3]
    ['aquarius']

    >>> tests[4]
    ['pisces']

    >>> tests[5]
    ['pisces']

    >>> tests[6]
    ['aries']

    >>> tests[7]
    ['aries']

    >>> tests[8]
    ['taurus']

    >>> tests[9]
    ['taurus']

    >>> tests[10]
    ['gemini']

    >>> tests[11]
    ['gemini']

    >>> tests[12]
    ['cancer']

    >>> tests[13]
    ['cancer']

    >>> tests[14]
    ['leo']

    >>> tests[15]
    ['leo']

    >>> tests[16]
    ['virgo']

    >>> tests[17]
    ['virgo']

    >>> tests[18]
    ['libra']

    >>> tests[19]
    ['libra']

    >>> tests[20]
    ['scorpio']

    >>> tests[21]
    ['scorpio']

    >>> tests[22]
    ['sagittarius']

    >>> tests[23]
    ['sagittarius']

    """
    # TODO: Your code below
    month = str(input("Enter your month of birth: "))
    day = int(input("Enter your day of birth: "))
    if (month == "december" and day >= 22) or (month == "january" and day <= 19):
        print("Your zodiac sign is Capricorn")
    elif (month == "january" and day >= 20) or (month == "february" and day <= 18):
        print("Your zodiac sign is Aquarius")
    elif (month == "february" and day >= 19) or (month == "march" and day <= 20):
        print("Your zodiac sign is Pisces")
    elif (month == "march" and day >= 21) or (month == "april" and day <= 19):
        print("Your zodiac sign is Aries")
    elif (month == "april" and day >= 20) or (month == "may" and day <= 20):
        print("Your zodiac sign is Taurus")
    elif (month == "may" and day >= 21) or (month == "june" and day <= 20):
        print("Your zodiac sign is Gemini")
    elif (month == "june" and day >= 21) or (month == "july" and day <= 22):
        print("Your zodiac sign is Cancer")
    elif (month == "july" and day >= 23) or (month == "august" and day <= 22):
        print("Your zodiac sign is Leo")
    elif (month == "august" and day >= 23) or (month == "september" and day <= 22):
        print("Your zodiac sign is Virgo")
    elif (month == "september" and day >= 23) or (month == "october" and day <= 22):
        print("Your zodiac sign is Libra")
    elif (month == "october" and day >= 23) or (month == "november" and day <= 21):
        print("Your zodiac sign is Scorpio")
    elif (month == "november" and day >= 22) or (month == "december" and day <= 21):
        print("Your zodiac sign is Sagittarius")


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
