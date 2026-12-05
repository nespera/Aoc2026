import sys

from color import Robot

def main():
    input_colors = sys.stdin.readline()
    robot = Robot()
    robot.steps(Robot.maximize(input_colors))
    print(robot.distance)

if __name__ == "__main__":
    main()