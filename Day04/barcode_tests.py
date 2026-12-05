import pytest

from barcodes import Barcode


def test_setup():
    with pytest.raises(ValueError):
        Barcode("")
    with pytest.raises(ValueError):
        Barcode("roygbiv?")
    Barcode("roygbv?")

def test_can_split():
    assert not Barcode("royroy").can_split(1)
    assert not Barcode("royroy").can_split(2)
    assert Barcode("royroy").can_split(3)
    assert Barcode("royro").can_split(3)

    assert Barcode("r?????").can_split(1)
    assert Barcode("r?????").can_split(2)

    assert not Barcode("ro?r?y").can_split(1)
    assert not Barcode("ro?r?y").can_split(2)
    assert Barcode("ro?r?y").can_split(3)

def test_instructions():
    assert Barcode("royroy").instructions() == 3
    assert Barcode("r?????").instructions() == 1
    assert Barcode("ro?r?y").instructions() == 3

    assert Barcode("rgbrgbrgbr").instructions() == 3
    assert Barcode("?rv").instructions() == 2
    assert Barcode("o??v???y").instructions() == 5
    assert Barcode("??bg?v??").instructions() == 4
    assert Barcode("??b?????").instructions() == 1
    assert Barcode("???").instructions() == 1