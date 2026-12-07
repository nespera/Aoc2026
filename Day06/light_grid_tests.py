import pytest

from light_grid import InstructionLine


def test_invalid_parse():
    with pytest.raises(ValueError):
        InstructionLine("invalid").parse()
    with pytest.raises(ValueError):
        InstructionLine("10").parse()
    with pytest.raises(ValueError):
        InstructionLine("10-").parse()

def test_valid_parse():
    assert InstructionLine("67-42").parse() == {(67, 42)}
    assert InstructionLine("67-42,107,1997").parse() == {(67, 42),(67, 107),(67, 1997)}
