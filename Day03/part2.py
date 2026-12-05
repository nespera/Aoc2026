import sys

from trees import Trees


def main():
    input_trees = [r.strip() for r in sys.stdin.readlines() if r.strip()]
    trees = Trees(input_trees)
    print(trees.count_rot_squares())

if __name__ == "__main__":
    main()