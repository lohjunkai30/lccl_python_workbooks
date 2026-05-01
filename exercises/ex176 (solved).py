"""
Exercise 176: The NATO Phonetic Alphabet

A spelling alphabet is a set of words, each of which stands for one of the 26 letters
in the alphabet. While many letters are easily misheard over a low quality or noisy
communication channel, the words used to represent the letters in a spelling alphabet
are generally chosen so that each sounds distinct and is difficult to confuse with any
other. The NATO phonetic alphabet is a widely used spelling alphabet. Each letter
and its associated word is shown in Table8.1.
Write a program that reads a word from the user and then displays its phonetic
spelling. For example, if the user enters Hello then the program should output
Hotel Echo Lima Lima Oscar. Your program should use a recursive func-
tion to perform this task. Do not use a loop anywhere in your solution. Any non-letter
characters entered by the user should be ignored.

Table 8.1 NATO phonetic alphabet
Letter Word Letter Word Letter Word
A Alpha J Juliet S Sierra
B Bravo K Kilo T Tango
C Charlie L Lima U Uniform
D Delta M Mike V Victor
E Echo N November W Whiskey
F Foxtrot O Oscar X Xray
G Golf P Papa Y Yankee
H Hotel Q Quebec Z Zulu

"""

nato_dict = {
    "A": "Alpha",
    "B": "Bravo",
    "C": "Charlie",
    "D": "Delta",
    "E": "Echo",
    "F": "Foxtrot",
    "G": "Golf",
    "H": "Hotel",
    "I": "India",
    "J": "Juliet",
    "K": "Kilo",
    "L": "Lima",
    "M": "Mike",
    "N": "November",
    "O": "Oscar",
    "P": "Papa",
    "Q": "Quebec",
    "R": "Romeo",
    "S": "Sierra",
    "T": "Tango",
    "U": "Uniform",
    "V": "Victor",
    "W": "Whiskey",
    "X": "Xray",
    "Y": "Yankee",
    "Z": "Zulu",
}


def nato_phonetic(a):
    """
    Recursively converts a word to its NATO phonetic alphabet representation.

    >>> nato_phonetic('')
    ''

    >>> nato_phonetic('Hello')
    'Hotel Echo Lima Lima Oscar'

    >>> nato_phonetic('Python')
    'Papa Yankee Tango Hotel Oscar November'

    >>> nato_phonetic('123abc!')
    'Alpha Bravo Charlie'

    """
    # TODO: Your code below
    if a == "":
        return ""
    else:
        if a[0].isalpha():
            return (f"{nato_dict[a[0].upper()]} " + nato_phonetic(a[1:])).strip()
        else:
            return nato_phonetic(a[1:])


def main():
    r"""
    ***************************************************************************
    Exercise 176: The NATO Phonetic Alphabet
    ***************************************************************************
    Test or demonstrate your code below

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
