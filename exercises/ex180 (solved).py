"""
Exercise 180: String Edit Distance

The edit distance between two strings is a measure of their similarity. The smaller the
edit distance, the more similar the strings are with regard to the minimum number of
insert, delete and substitute operations needed to transform one string into the other.
Consider the strings kitten and sitting. The first string can be transformed
into the second string with the following operations: Substitute the k with an s,
substitute the e with an i, and insert a g at the end of the string. This is the smallest
number of operations that can be performed to transform kitten into sitting.
As a result, the edit distance is 3.
Write a recursive function that computes the edit distance between two strings.
Use the following algorithm:

Let s and t be the strings
If the length of s is 0 then
    Return the length of t
Else if the length of t is 0 then
    Return the length of s
Else
    Set cost to 0
    If the last character in s does not equal the last character in t then
    Set cost to 1
    Set d1 equal to the edit distance between all characters except the last one
    in s, and all characters in t, plus 1
    Set d2 equal to the edit distance between all characters in s, and all
    characters except the last one in t, plus 1
    Set d3 equal to the edit distance between all characters except the last one
    in s, and all characters except the last one in t, plus cost
    Return the minimum of d1, d2 and d3

Use your recursive function to write a program that reads two strings from the
user and displays the edit distance between them.
"""

def edit_distance(a, b):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> edit_distance('kitten', 'kitten')
    0

    >>> edit_distance('kitten', 'sitting')
    3

    >>> edit_distance('flaw', 'lawn')
    2

    >>> edit_distance('intention', 'execution')
    5

    """
    # TODO: Your code below
    if len(a) == 0:
        return len(b)
    elif len(b) == 0:
        return len(a)
    else:
        cost = 0
        if a[-1] != b[-1]:
            cost +=1
        d1 = edit_distance(a[:-1], b) + 1 
        d2 = edit_distance(a, b[:-1]) + 1
        d3 = edit_distance(a[:-1], b[:-1]) + cost
        return min(d1,d2,d3)


def main():
    r"""
    ***************************************************************************
    Exercise 180: String Edit Distance
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below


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
