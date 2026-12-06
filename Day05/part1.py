from microwave import *

def main():
    numbers_seen: set[int] = set()
    instructions: list[Operation] = [SimpleNumber(6), Star(8), SimpleNumber(9), Octal(), Backspace(), Star(9), Slash(3), Replace(0, 5), Replace(1, 9)]
    Microwave.traverse(instructions, numbers_seen, depth=0, max_depth=3, current_value=0)
    print(sum(numbers_seen))

if __name__ == "__main__":
    main()