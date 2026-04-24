"""
Exercise 37: Vowel or Consonant (Solved, 16 Lines)

In this exercise, you will create a program that reads a letter of the alphabet from the
user. If the user enters a, e, i, o, or u then your program should display a message
indicating that the entered letter is a vowel. If the user enters y then your program
should display a message indicating that sometimes y is a vowel, and sometimes y is
a consonant. Otherwise, your program should display a message indicating that the
letter is a consonant.
"""


def main():
    """

    ***************************************************************************
    Exercise 37: Vowel or Consonant
    ***************************************************************************

    >>> from testing import *
    >>> inputs = list("abcdefghijklmnopqrstuvwxyz") + ['NOT A CHARACTER', '']
    >>> batch_size = 1
    >>> regex = r'vowel|consonant|sometimes a vowel|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['vowel']

    >>> tests[1]
    ['consonant']

    >>> tests[2]
    ['consonant']

    >>> tests[3]
    ['consonant']

    >>> tests[4]
    ['vowel']

    >>> tests[5]
    ['consonant']

    >>> tests[6]
    ['consonant']

    >>> tests[7]
    ['consonant']

    >>> tests[8]
    ['vowel']

    >>> tests[9]
    ['consonant']

    >>> tests[10]
    ['consonant']

    >>> tests[11]
    ['consonant']

    >>> tests[12]
    ['consonant']

    >>> tests[13]
    ['consonant']

    >>> tests[14]
    ['vowel']

    >>> tests[15]
    ['consonant']

    >>> tests[16]
    ['consonant']

    >>> tests[17]
    ['consonant']

    >>> tests[18]
    ['consonant']

    >>> tests[19]
    ['consonant']

    >>> tests[20]
    ['vowel']

    >>> tests[21]
    ['consonant']

    >>> tests[22]
    ['consonant']

    >>> tests[23]
    ['consonant']

    >>> tests[24]
    ['sometimes a vowel']

    >>> tests[25]
    ['consonant']

    >>> tests[26]
    ['invalid']

    >>> tests[27]
    ['invalid']

    """
    # TODO: Your code below
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    letter = str(input("Please input a letter: "))
    mod_letter = letter.lower()  # string functions
    if len(mod_letter) != 1:
        print("Invalid") 
    elif mod_letter in vowels:
        print("Vowel")
    elif mod_letter == "y":
        print("Sometimes a vowel!")
    elif mod_letter in "bcdfghjklmnpqrstvwxz":
        print("Consonant!")
    


if __name__ == "__main__":
    import doctest

    results = doctest.testmod()
    print("=" * 75)
    if results.failed == 0:
        print("All tests passed!")
    else:
        print(f"{results.failed} test(s) failed.")
    print("=" * 75)

    print("Running main():")
    main()
