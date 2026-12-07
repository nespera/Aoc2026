import sys

from light_grid import *


def main():
    instruction_lines = [r.strip() for r in sys.stdin.readlines() if r.strip()]
    instructions = [InstructionLine(line) for line in instruction_lines]
    grid = Grid()
    grid.build(instructions)
    print(grid.central_node())


if __name__ == "__main__":
    main()