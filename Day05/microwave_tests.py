from microwave import Microwave, SimpleNumber, Star, Slash, Replace, Octal, Backspace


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