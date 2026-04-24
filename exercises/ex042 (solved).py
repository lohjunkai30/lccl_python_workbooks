"""
Exercise 42: Note to Frequency

The following table lists an octave of music notes, beginning with middle C, along
with their frequencies.
Note Frequency (Hz)
C4 261.63
D4 293.66
E4 329.63
F4 349.23
G4 392.00
A4 440.00
B4 493.88

Begin by writing a program that reads the name of a note from the user and
displays the note’s frequency. Your program should support all of the notes listed
previously.

Once you have your program working correctly for the notes listed previously
you should add support for all of the notes from C0 to C8. While this could be
done by adding many additional cases to your if statement, such a solution is
cumbersome, inelegant and unacceptable for the purposes of this exercise. 

Instead, you should exploit the relationship between notes in adjacent octaves. 
In particular, the frequency of any note in octave n 
is half the frequency of the corresponding note in octave n + 1. 

By using this relationship, you should be able to
add support for the additional notes without adding additional cases to your if
statement.

Hint: You will want to access the characters in the note entered by the user
individually when completing this exercise. Begin by separating the letter from
the octave. Then compute the frequency for that letter in the fourth octave using
the data in the table above. Once you have this frequency you should divide it
by 2^(4−x) , where x is the octave number entered by the user. This will halve or
double the frequency the correct number of times.
"""

def main():
    r"""
    ***************************************************************************
    Exercise 42: Note to Frequency
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['A1', 'B2', 'C3', 'D4', 'E5', 'D6', 'F7', 'G8', 'A1A', 'AA', '99']
    >>> batch_size = 1
    >>> regex = f'{REGEX_FLOAT_1DP}|invalid'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['55.0']

    >>> tests[1]
    ['123.4']

    >>> tests[2]
    ['130.8']

    >>> tests[3]
    ['293.6']

    >>> tests[4]
    ['659.2']

    >>> tests[5]
    ['1174.6']

    >>> tests[6]
    ['2793.8']

    >>> tests[7]
    ['6272.0']

    >>> tests[8]
    ['invalid']

    >>> tests[9]
    ['invalid']

    >>> tests[10]
    ['invalid']

    """
    # TODO: Your code below
    note = str(input("Please input a note: "))
    char, num = note[0], note[1:]
    if char not in "ABCDEFG":
        print("Invalid")
    try:
        num = float(num)
    except:
        print("Invalid")
        return
    if char == "C":
        freq = 261.63 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "D":
        freq = 293.66 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "E":
        freq = 329.63 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "F":
        freq = 349.23 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "G":
        freq = 392.00 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "A":
        freq = 440.00 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")
    elif char == "B":
        freq = 493.88 / (2 ** (4 - num))
        print(f"The frequency of {note} is {freq}")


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
