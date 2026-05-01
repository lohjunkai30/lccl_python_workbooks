"""
Exercise 182: Spelling with Element Symbols

Each chemical element has a standard symbol that is one, two or three letters long.
One game that some people like to play is to determine whether or not a word can be
spelled using only element symbols. For example, silicon can be spelled using the
symbols Si, Li, C, O and N. However, hydrogen cannot be spelled with any combi-
nation of element symbols.

Write a recursive function that determines whether or not a word can be spelled
using only element symbols. Your function will require two parameters: the word
that you are trying to spell and a list of the symbols that can be used. It will return a
string containing the symbols used to achieve the spelling as its result, or an empty
string if no spelling exists. Capitalization should be ignored when your function
searches for a spelling.

Create a program that uses your function to find and display all of the element
names that can be spelled using only element symbols. Display the names of the ele-
ments along with the sequences of symbols. For example, one line of your output
will be:
Silver can be spelled as SiLvEr

Your program will use the elements data set, which can be downloaded from the
author's website. This data set includes the names and symbols of all 118 chemical
elements.
"""

ELEMENT_SYMBOLS = {
    "h",  "he",
    "li", "be", "b",  "c",  "n",  "o",  "f",  "ne",
    "na", "mg", "al", "si", "p",  "s",  "cl", "ar",
    "k",  "ca", "sc", "ti", "v",  "cr", "mn", "fe", "co", "ni", "cu", "zn",
    "ga", "ge", "as", "se", "br", "kr",
    "rb", "sr", "y",  "zr", "nb", "mo", "tc", "ru", "rh", "pd", "ag", "cd",
    "in", "sn", "sb", "te", "i",  "xe",
    "cs", "ba", "la", "ce", "pr", "nd", "pm", "sm", "eu", "gd", "tb", "dy",
    "ho", "er", "tm", "yb", "lu",
    "hf", "ta", "w",  "re", "os", "ir", "pt", "au", "hg",
    "tl", "pb", "bi", "po", "at", "rn",
    "fr", "ra", "ac", "th", "pa", "u",  "np", "pu", "am", "cm",
    "bk", "cf", "es", "fm", "md", "no", "lr",
    "rf", "db", "sg", "bh", "hs", "mt", "ds", "rg", "cn",
    "nh", "fl", "mc", "lv", "ts", "og"
}

# part1: writing a testcase
def test_is_valid(word: str):
    """
    In this exercise, there can be multiple way to spell a word.

    For example the word 'Silicon' can be represented as either
        1. 'SiLiCON' -> Si Li C O N
        2. 'SiLiCoN' -> Si Li Co N
        3. 'SILiCON' -> S I Li C O N
    all of which are equally valid.

    Thus, you will need to write a function (testcase) to check whether
    your 'spell_with_elements' function outputs the correct result.

    Complete this function before working on the 'spell_with_elements'.

    You do NOT need to use recursion, though you are welcomed to if you choose to do so.

    >>> test_is_valid('silicon')
    False
    >>> test_is_valid('silver')
    False
    >>> test_is_valid("usilver")
    False

    >>> test_is_valid('SiLvEr')
    True
    >>> test_is_valid('SiLiCON')
    True
    >>> test_is_valid('SiLiCoN')
    True
    >>> test_is_valid("USiLvEr")
    True

    """
    # TODO: Your code below
    symbol = ""
    for char in word:
        if char.isupper():
            if symbol not in ELEMENT_SYMBOLS and symbol != "":
                return False
            else:
                symbol = char.lower()
        else:
            symbol += char
    if symbol in ELEMENT_SYMBOLS:
        return True
    else:
        return False
        





# part2: spelling out the word.
def spell_with_elements(word: str, symbols: set) -> str:
    """
    Determines if a word can be spelled using element symbols recursively.

    >>> test_is_valid(spell_with_elements("SiLvEr", ELEMENT_SYMBOLS))
    True

    >>> test_is_valid(spell_with_elements("Silicon", ELEMENT_SYMBOLS))
    True

    >>> test_is_valid(spell_with_elements("usilver", ELEMENT_SYMBOLS))
    True

    >>> spell_with_elements("hydrogen", ELEMENT_SYMBOLS)
    ''

    >>> spell_with_elements("Oxygen", ELEMENT_SYMBOLS)
    ''

    """
    # TODO: Your code below
    if word == "":
        return ""
    for i in range(1,3):
        prefix = word[:i].lower()
        rest = word[i:]
        if prefix in symbols:
            result = spell_with_elements(rest, symbols)
            if rest == "" or result != '':
                return prefix.capitalize() + result
    return ""

def main():
    r"""
    ***************************************************************************
    Exercise 182: Spelling with Element Symbols
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    fname = "elements.txt"
    elements = open(fname, "r")
    lines = elements.readlines()
    for line in lines:
        info = line.split(",")
        element = info[0].lower()
        result = spell_with_elements(element)
        if result != '':
            print(f"{info[0]} can be spelled as {result}")
    elements.close()

    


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
