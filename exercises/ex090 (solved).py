"""
Exercise 90: The Twelve Days of Christmas (Solved, 52 Lines)

The Twelve Days of Christmas is a repetitive song that describes an increasingly
long list of gifts sent to one’s true love on each of 12 days. A single gift is sent on
the first day. A new gift is added to the collection on each additional day, and then
the complete collection is sent.

Write a program that displays the complete lyrics for The Twelve Days of Christ-
mas. Your program should include a function that displays one verse of the song. It
will take the verse number as its only parameter. Then your program should call this
function 12 times with integers that increase from 1 to 12.
Each item that is sent to the recipient in the song should only appear in your
program once, with the possible exception of the partridge. It may appear twice if
that helps you handle the difference between “A partridge in a pear tree” in the first
verse and “And a partridge in a pear tree” in the subsequent verses. Import your
solution to Exercise 89 to help you complete this exercise.

"""

from ex089 import int_to_ord

def int_to_ord(num):
    dict1 = {
        1: "first",
        2: "second",
        3: "third",
        4: "fourth",
        5: "fifth",
        6: "sixth",
        7: "seventh",
        8: "eighth",
        9: "ninth",
        10: "tenth",
        11: "eleventh",
        12: "twelfth",
    }
    return dict1[num]

def get_gift(day_of_week: int) -> str:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> get_gift(1)
    'A partridge in a pear tree'
    >>> get_gift(2)
    'Two turtle doves'
    >>> get_gift(3)
    'Three French hens'
    >>> get_gift(4)
    'Four calling birds'
    >>> get_gift(5)
    'Five golden rings'
    >>> get_gift(6)
    'Six geese a-laying'
    >>> get_gift(7)
    'Seven swans a-swimming'
    >>> get_gift(8)
    'Eight maids a-milking'
    >>> get_gift(9)
    'Nine ladies dancing'
    >>> get_gift(10)
    'Ten lords a-leaping'
    >>> get_gift(11)
    'Eleven pipers piping'
    >>> get_gift(12)
    'Twelve drummers drumming'

    """
    # TODO: Your code below
    dict1 = {
        1: "A partridge in a pear tree",
        2: "Two turtle doves",
        3: "Three French hens",
        4: "Four calling birds",
        5: "Five golden rings",
        6: "Six geese a-laying",
        7: "Seven swans a-swimming",
        8: "Eight maids a-milking",
        9: "Nine ladies dancing",
        10: "Ten lords a-leaping",
        11: "Eleven pipers piping",
        12: "Twelve drummers drumming",
    }
    return dict1[day_of_week]


def show_verse(n: int) -> None:
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> show_verse(1) # doctest: +REPORT_NDIFF
    On the first day of Christmas
    my true love sent to me:
    A partridge in a pear tree.

    >>> show_verse(2) # doctest: +REPORT_NDIFF
    On the second day of Christmas
    my true love sent to me:
    Two turtle doves,
    And a partridge in a pear tree.

    >>> show_verse(3) # doctest: +REPORT_NDIFF
    On the third day of Christmas
    my true love sent to me:
    Three French hens,
    Two turtle doves,
    And a partridge in a pear tree.

    >>> show_verse(12) # doctest: +REPORT_NDIFF
    On the twelfth day of Christmas
    my true love sent to me:
    Twelve drummers drumming,
    Eleven pipers piping,
    Ten lords a-leaping,
    Nine ladies dancing,
    Eight maids a-milking,
    Seven swans a-swimming,
    Six geese a-laying,
    Five golden rings,
    Four calling birds,
    Three French hens,
    Two turtle doves,
    And a partridge in a pear tree.

    """
    # TODO: Your code below
    day = int_to_ord(n)
    list_of_sentences = []
    list_of_sentences.append(f"On the {day} day of Christmas\nmy true love sent to me:")
    if n == 1:
        list_of_sentences.append(f"\n{get_gift(1)}.")
    else:
        for i in range(n, 1, -1):
            list_of_sentences.append(f"\n{get_gift(i)},")
        list_of_sentences.append("\nAnd a partridge in a pear tree.")
    print("".join(list_of_sentences))


def main():
    """
    ***************************************************************************
    Exercise 90: The Twelve Days of Christmas
    ***************************************************************************
    Test or demonstrate your code here

    """
    # TODO: Your code below
    for i in range(1,13):
        show_verse(i)


if __name__ == "__main__":
    import doctest

    doctests = doctest.testmod()
    print("=" * 75)
    if doctests.failed == 0:
        print("All tests passed!")
    else:
        print(f"{doctests.failed} tests failed!")
    print("=" * 75)

    print("main():")
    main()
