"""
Exercise 76: Multiple Word Palindromes

There are numerous phrases that are palindromes when spacing is ignored. Examples
include “go dog”, “flee to me remote elf” and “some men interpret nine memos”,
among many others. Extend your solution to Exercise 75 so that it ignores spacing
while determining whether or not a string is a palindrome. For an additional challenge,
further extend your solution so that it also ignores punctuation marks and treats
uppercase and lowercase letters as equivalent.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 76: Multiple Word Palindromes
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['go dog', 'hello world', 'flee to me remote elf', 'A man, a plan, a canal, Panama!', 'wow']
    >>> batch_size = 1
    >>> regex = r'is a palindrome|is not a palindrome'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['is a palindrome']

    >>> tests[1]
    ['is not a palindrome']

    >>> tests[2]
    ['is a palindrome']

    >>> tests[3]
    ['is a palindrome']

    >>> tests[4]
    ['is a palindrome']

    """
    # TODO: Your code below
    sentence = list(input().replace(" ", ""))
    raw_letters = [char.lower() for char in sentence if char.isalpha()]
    mod_sentence = "".join(raw_letters)
    rev_sentence = "".join(raw_letters[::-1])
    for i,j in zip(mod_sentence, rev_sentence):
        if i != j:
            print("is not a palindrome")
            return
    print("is a palindrome")
    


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
