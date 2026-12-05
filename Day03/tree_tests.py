import pytest

from trees import Trees


def test_setup():
    with pytest.raises(ValueError):
        Trees([])
    with pytest.raises(ValueError):
        Trees(["a", "a"])
    with pytest.raises(ValueError):
        Trees(["ab", "a"])
    Trees(["a"])
    Trees(["ab", "cd"])
    Trees(["abc", "cde", "efg"])


def test_count():
    assert Trees(["..", ".#"]).count_squares() == 0
    assert Trees(["...", ".#.", "..."]).count_squares() == 0
    assert Trees(["#...#", ".....", ".....", ".....", "#...#"]).count_squares() == 1
    assert Trees([".#..#", ".....", ".....", ".#..#", "....."]).count_squares() == 1
    assert Trees([".....", ".....", ".##..", ".##..", "....."]).count_squares() == 1
    assert Trees(["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]).count_squares() == 1
    assert Trees(["#..#", ".##.", ".##.", "#..#"]).count_squares() == 2
    assert Trees(["#...#", ".....", "..#.#", ".....", "#.#.#"]).count_squares() == 2
    assert Trees(["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]).count_squares() == 2
    assert Trees([".##..", ".##.#", ".....", "#.##.", "..##."]).count_squares() == 2
    assert Trees(["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]).count_squares() == 5
    assert Trees(["#####", "#####", "#####", "#####", "#####"]).count_squares() == 30

def test_rot_count():
    assert Trees(["#...#", ".....", ".....", ".....", "#...#"]).count_squares(allow_rotated=True) == 1
    assert Trees([".#...", "....#", ".....", "#....", "...#."]).count_squares(allow_rotated=True) == 1
    assert Trees(["..#..", ".....", "#...#", ".....", "..#.."]).count_squares(allow_rotated=True) == 1
    assert Trees(["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."]).count_squares(allow_rotated=True) == 1
    assert Trees(["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"]).count_squares(allow_rotated=True) == 6
    assert Trees(["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]).count_squares(allow_rotated=True) == 6
    assert Trees(["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]).count_squares(allow_rotated=True) == 5
    assert Trees(["#######", "#######", "#######", "#######", "#######", "#######", "#######"]).count_squares(allow_rotated=True) == 196

