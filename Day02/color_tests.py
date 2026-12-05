from color import Robot

def test_step():
    robot = Robot()
    assert robot.distance == 0
    robot.step("o")
    assert robot.distance == 1
    robot.step("b")
    assert robot.distance == 4
    robot.step("b")
    assert robot.distance == 10
    robot.step("v")
    assert robot.distance == 11
    robot.step("b")
    assert robot.distance == 16

def test_steps():
    robot = Robot()
    assert robot.distance == 0
    robot.steps("obbvb")
    assert robot.distance == 16

def test_maximize():
    assert Robot.maximize("rybryb") == "rrbbyy"
    assert Robot.maximize("vrvbvg") == "rvvvbg"

def test_maximize_steps():
    robot1 = Robot()
    steps1 = Robot.maximize("groovyyoyo")
    robot1.steps(steps1)
    assert robot1.distance == 55

    robot2= Robot()
    steps2 = Robot.maximize("roygbvroygbvroygbv")
    robot2.steps(steps2)
    assert robot2.distance == 103
