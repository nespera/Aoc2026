import pytest

from light_grid import InstructionLine, Grid, Node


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

def test_build_grid():
    grid = Grid()
    grid.build([InstructionLine("67-42"), InstructionLine("67-107"), InstructionLine("67-1997")])
    assert len(grid.nodes) == 4
    assert grid.nodes.keys() == {42, 67, 107, 1997}
    assert grid.nodes.get(67) == Node(67, {42,107,1997})

def test_central_node_leaves_original():
    grid = Grid()
    grid.build([InstructionLine("67-42"), InstructionLine("67-107"), InstructionLine("67-1997")])

    grid.central_node()

    assert len(grid.nodes) == 4
    assert grid.nodes.keys() == {42, 67, 107, 1997}
    assert grid.nodes.get(67) == Node(67, {42,107,1997})

def test_central_node():
    grid = Grid()
    grid.build([InstructionLine("7-8"),
                InstructionLine("6-9,8"),
                InstructionLine("1-4,6"),
                InstructionLine("5-7,6,2"),
                InstructionLine("9-2,4"),
                InstructionLine("3-1"),
                InstructionLine("8-3")
                ])
    assert len(grid.nodes) == 9
    assert grid.central_node() == 6