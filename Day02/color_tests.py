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

