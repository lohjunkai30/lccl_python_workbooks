"""
Exercise 186: Run-Length Encoding

Write a recursive function that implements the run-length compression technique
described in Exercise 185. Your function will take a list or a string as its only argu-
ment. It should return the run-length compressed list as its only result. Include a main
program that reads a string from the user, compresses it, and displays the run-length
encoded result.
Hint: You may want to include a loop inside the body of your recursive function.
"""


def compress(a):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> compress('')
    []

    >>> compress('AAAAAADDDDEEE')
    ['A', 6, 'D', 4, 'E', 3]

    >>> compress('AABCCC')
    ['A', 2, 'B', 1, 'C', 3]

    """
    # TODO: Your code below
    if a == "":
        return []
    char = a[0]
    count = 0
    for i in range(len(a)):
        if a[i] == char:
            count +=1
            char = a[i]
        else:
            break
    return [char, count] + compress(a[count:])
    
    



def main():
    r"""
    ***************************************************************************
    Exercise 186: Run-Length Encoding
    ***************************************************************************
    Test or demonstrate your code below

    """
    # TODO: Your code below
    string1 = str(input())
    print(compress(string1))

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
