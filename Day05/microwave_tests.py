from microwave import Microwave, SimpleNumber, Star, Slash, Replace, Octal, Backspace, Operation


def test_simple_number():
    microwave = Microwave()
    assert microwave.display == 0
    microwave.apply(SimpleNumber(3))
    assert microwave.display == 3
    microwave.apply(SimpleNumber(3))
    assert microwave.display == 33

def test_star():
    microwave = Microwave()
    assert microwave.display == 0
    microwave.apply(Star(11))
    assert microwave.display == 0

    microwave2 = Microwave(123)
    assert microwave2.display == 123
    microwave2.apply(Star(11))
    assert microwave2.display == 1353

def test_slash():
    microwave = Microwave()
    assert microwave.display == 0
    microwave.apply(Slash(11))
    assert microwave.display == 0

    microwave2 = Microwave(118)
    assert microwave2.display == 118
    microwave2.apply(Slash(7))
    assert microwave2.display == 16
    microwave2.apply(Slash(7))
    assert microwave2.display == 2

    microwave3 = Microwave(27)
    assert microwave3.display == 27
    microwave3.apply(Slash(3))
    assert microwave3.display == 9
    microwave3.apply(Slash(3))
    assert microwave3.display == 3
    microwave3.apply(Slash(3))
    assert microwave3.display == 1
    microwave3.apply(Slash(3))
    assert microwave3.display == 0

def test_replace():
    microwave = Microwave(101)
    assert microwave.display == 101
    microwave.apply(Replace(1,8))
    assert microwave.display == 808

    microwave2 = Microwave()
    assert microwave2.display == 0
    microwave2.apply(Replace(0, 8))
    assert microwave2.display == 8

def test_oct():
    microwave = Microwave(123)
    assert microwave.display == 123
    microwave.apply(Octal())
    assert microwave.display == 173
    microwave.apply(Octal())
    assert microwave.display == 255

def test_backspace():
    microwave = Microwave(26)
    assert microwave.display == 26
    microwave.apply(Backspace())
    assert microwave.display == 2
    microwave.apply(Backspace())
    assert microwave.display == 0
    microwave.apply(Backspace())
    assert microwave.display == 0

def test_traverse():
    instructions: list[Operation] = [SimpleNumber(9), Star(9), Slash(2), Replace(1, 9), Octal(), Backspace()]
    numbers_seen=set()
    Microwave.traverse(instructions, numbers_seen=numbers_seen, depth=0, max_depth=3, current_value=0)
    assert numbers_seen == {0,1,2,4,5,8,9,11,13,36,40,49,81,89,99,119,121,143,729,819,891,999}
    assert sum(numbers_seen) == 4268

def test_part1():
    instructions: list[Operation] = [SimpleNumber(6), Star(8), SimpleNumber(9), Octal(), Backspace(), Star(9), Slash(3), Replace(0, 5), Replace(1, 9)]
    numbers_seen=set()
    Microwave.traverse(instructions, numbers_seen=numbers_seen, depth=0, max_depth=3, current_value=0)
    assert sum(numbers_seen) == 29224

def test_max_4_digits():
    microwave = Microwave(4096)
    assert microwave.display == 4096
    microwave.apply(Star(2))
    assert microwave.display == 8192
    microwave.apply(Star(2))
    assert microwave.display == 8192

def test_infinite_traverse():
    instructions: list[Operation] = [SimpleNumber(9), Star(9), Slash(2), Replace(1, 9), Octal(), Backspace()]
    numbers_seen=set()
    Microwave.traverse_no_recurse(instructions, numbers_seen=numbers_seen, next_values={0})
    assert sum(numbers_seen) == 35332647