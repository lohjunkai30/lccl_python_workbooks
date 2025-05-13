"""
Exercise 183: Element Sequences

Some people like to play a game that constructs a sequence of chemical elements
where each element in the sequence begins with the last letter of its predecessor.
For example, if a sequence begins with Hydrogen, then the next element must be an
element that begins with N, such as Nickel. The element following Nickel must begin
with L, such as Lithium. The element sequence that is constructed cannot contain
any duplicates. When played alone the goal of the game is to construct the longest
possible sequence of elements. When played with two players, the goal is to select
an element that leaves your opponent without an option to add to the sequence.
Write a program that reads the name of an element from the user and uses a
recursive function to find the longest sequence of elements that begins with that
value. Display the sequence once it has been computed. Ensure that your program
responds in a reasonable way if the user does not enter a valid element name.

Hint: It may take your program up to two minutes to find the longest sequence
for some elements. As a result, you might want to use elements like Molyb-
denum and Magnesium as your first test cases. Each has a longest sequence
that is only 8 elements long which your program should find in a fraction of a
second.
"""

elements = {
    "h": ["hydrogen", "helium", "holmium", "hafnium", "hassium"],
    "l": ["lithium", "lanthanum", "lutetium", "lead", "lawrencium", "livermorium"],
    "b": ["beryllium", "boron", "bromine", "barium", "bismuth", "berkelium", "bohrium"],
    "c": [
        "carbon",
        "chlorine",
        "calcium",
        "chromium",
        "cobalt",
        "copper",
        "cadmium",
        "cesium",
        "cerium",
        "curium",
        "californium",
        "copernicium",
    ],
    "n": [
        "nitrogen",
        "neon",
        "nickel",
        "niobium",
        "neodymium",
        "neptunium",
        "nobelium",
        "nihonium",
    ],
    "o": ["oxygen", "osmium", "oganesson"],
    "f": ["fluorine", "francium", "fermium", "flerovium"],
    "s": [
        "sodium",
        "silicon",
        "sulfur",
        "scandium",
        "selenium",
        "strontium",
        "silver",
        "samarium",
        "seaborgium",
    ],
    "m": [
        "magnesium",
        "manganese",
        "molybdenum",
        "mercury",
        "mendelevium",
        "meitnerium",
        "moscovium",
    ],
    "a": [
        "aluminum",
        "argon",
        "arsenic",
        "antimony",
        "astatine",
        "actinium",
        "americium",
    ],
    "p": [
        "phosphorus",
        "potassium",
        "palladium",
        "praseodymium",
        "promethium",
        "platinum",
        "polonium",
        "protactinium",
        "plutonium",
    ],
    "t": [
        "titanium",
        "technetium",
        "tin",
        "tellurium",
        "terbium",
        "thulium",
        "tantalum",
        "tungsten",
        "thallium",
        "thorium",
        "tennessine",
    ],
    "v": ["vanadium"],
    "i": ["iron", "indium", "iodine", "iridium"],
    "z": ["zinc", "zirconium"],
    "g": ["gallium", "germanium", "gadolinium", "gold"],
    "k": ["krypton"],
    "r": [
        "rubidium",
        "ruthenium",
        "rhodium",
        "rhenium",
        "radon",
        "radium",
        "rutherfordium",
        "roentgenium",
    ],
    "y": ["yttrium", "ytterbium"],
    "x": ["xenon"],
    "e": ["europium", "erbium", "einsteinium"],
    "d": ["dysprosium", "dubnium", "darmstadtium"],
    "u": ["uranium"],
}


def find_longest_sequence(a, b=None):
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> find_longest_sequence('Magnesium')
    ['magnesium', 'manganese', 'europium', 'molybdenum', 'mercury', 'yttrium', 'mendelevium', 'meitnerium', 'moscovium']

    >>> find_longest_sequence('gold')
    ['gold', 'dysprosium', 'magnesium', 'manganese', 'europium', 'molybdenum', 'mercury', 'yttrium', 'mendelevium', 'meitnerium', 'moscovium']

    """
    # TODO: Your code below
    ...


def get_all_elements():
    """
    # TODO: Add a brief description detailing its purpose and any inputs or outputs
    # e.g. 'Calculate and return the square of a number.'

    >>> len(get_all_elements()) > 0
    True

    """
    # TODO: Your code below
    ...


def main():
    r"""
    ***************************************************************************
    Exercise 183: Element Sequences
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
