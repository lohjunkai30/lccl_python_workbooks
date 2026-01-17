"""
Exercise 56: Frequency to Name

Electromagnetic radiation can be classified into one of 7 categories according to its
frequency, as shown in the table below:

    Name              Frequency Range (Hz)
    ---------------------------------------
    Radio Waves       Less than 3 × 10^9
    Microwaves        3 × 10^9 to less than 3 × 10^12
    Infrared Light    3 × 10^12 to less than 4.3 × 10^14
    Visible Light     4.3 × 10^14 to less than 7.5 × 10^14
    Ultraviolet Light 7.5 × 10^14 to less than 3 × 10^17
    X-Rays            3 × 10^17 to less than 3 × 10^19
    Gamma Rays        3 × 10^19 or more

Write a program that reads the frequency of some radiation from the user and
displays the name of the radiation as part of an appropriate message.
"""


def main():
    r"""
    ***************************************************************************
    Exercise 56: Frequency to Name
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['2.5e9', '5e10', '3.5e13', '5e14', '1e15', '1e18', '4e19']
    >>> batch_size = 1
    >>> regex = r'radio|microwaves|infrared|visible|ultraviolet|x-rays|gamma'
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    **************************************************************************

    >>> tests[0]
    ['radio']

    >>> tests[1]
    ['microwaves']

    >>> tests[2]
    ['infrared']

    >>> tests[3]
    ['visible']

    >>> tests[4]
    ['ultraviolet']

    >>> tests[5]
    ['x-rays']

    >>> tests[6]
    ['gamma']

    """
    # TODO: Your code below
    frequency = float(input("Insert the frequency: "))
    if frequency < 3e9:
        name = "Radio Waves"
    elif frequency < 3e12:
        name = "Microwaves"
    elif frequency < 4.3e14:
        name = "Infrared Light"
    elif frequency < 7.5e14:
        name = "Visible Light"
    elif frequency < 3e17:
        name = "Ultraviolet Light"
    elif frequency < 3e19:
        name = "X-Rays"
    else:
        name = "Gamma Rays"

    # display result (may be wrong btw)
    print(f"The radiation with a frequency of {frequency:.2e} Hz is {name}.")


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
