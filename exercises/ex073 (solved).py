"""
Exercise 73: Caesar Cipher

One of the first known examples of encryption was used by Julius Caesar. Caesar
needed to provide written instructions to his generals, but he didn’t want his enemies
to learn his plans if the message slipped into their hands. As a result, he developed
what later became known as the Caesar cipher.

The idea behind this cipher is simple (and as such, it provides no protection against
modern code breaking techniques). Each letter in the original message is shifted by
3 places. As a result, A becomes D, B becomes E, C becomes F, D becomes G, etc.

The last three letters in the alphabet are wrapped around to the beginning: X becomes
A, Y becomes B and Z becomes C. Non-letter characters are not modified by the
cipher.

Write a program that implements a Caesar cipher. Allow the user to supply the
message and the shift amount, and then display the shifted message. Ensure that
your program encodes both uppercase and lowercase letters. Your program should
also support negative shift values so that it can be used both to encode messages and
decode messages.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 73: Caesar Cipher
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['Hello, World!', '3', 'Khoor, Zruog!', '-3', 'Hello', '99', 'Czggj', '-99']
    >>> batch_size = 2
    >>> regex = REGEX_STR_ANY
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> outputs[0]
    'Khoor, Zruog!'

    >>> outputs[1]
    'Hello, World!'

    >>> outputs[2]
    'Czggj'

    >>> outputs[3]
    'Hello'

    """
    # TODO: Your code below
    original_string = str(input())
    result_string = ""
    key = int(input())
    encrypt = True if key >=0 else False
    shift = abs(key) % 26
    alphastring_lower = "abcdefghijklmnopqrstuvwxyz"
    if encrypt:
        for char in original_string:
            if char.isalpha():
                lower = char.islower()
                destination_char = (alphastring_lower.index(char.lower())+shift)%26
                result_string += alphastring_lower[destination_char] if lower else alphastring_lower[destination_char].upper()
            else:
                result_string += char
    else:
        for char in original_string:
            if char.isalpha():
                lower = char.islower()
                destination_char = (alphastring_lower.index(char.lower())-shift) % 26
                result_string += (
                    alphastring_lower[destination_char]
                    if lower
                    else alphastring_lower[destination_char].upper()
                )
            else:
                result_string += char
    print(result_string)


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
