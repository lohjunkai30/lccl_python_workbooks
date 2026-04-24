"""
Exercise 8: Widgets and Gizmos (15 Lines)

An online retailer sells two products: widgets and gizmos. Each widget weighs 75
grams. Each gizmo weighs 112 grams. Write a program that reads the number of
widgets and the number of gizmos from the user. Then your program should compute
and display the total weight of the parts.

"""


def main():
    r"""
    ***************************************************************************
    Exercise 8:  Total weight of widgets and gizmos.
    ***************************************************************************

    >>> from testing import *
    >>> inputs = ['10', '5'] + ['1.0', '1.0']
    >>> batch_size = 2
    >>> regex = REGEX_INT
    >>> stdout, outputs, tests = simulate_input(main, inputs, batch_size, regex)

    ***************************************************************************

    >>> tests[0]
    ['1310']

    >>> tests[1]
    ["valueerror: invalid literal for int() with base 10: '1.0'"]

    """
    widget_weight = 75
    gizmo_weight = 112

    print("Hello! Input the number of widgets you have!")
    widget_num = int(input())
    
    print("Hello! Input the number of gizmos you have!")
    gizmo_num = int(input())
    total_weight = (widget_num * widget_weight) + (gizmo_weight * gizmo_num)
    print(
        f"Your total weight is {total_weight}grams!"
    )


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
