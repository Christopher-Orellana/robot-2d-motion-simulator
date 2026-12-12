import numpy as np
from src.robot_sim.pose import Pose2D
from src.robot_sim.vectors import displacement

## Test for finding funtions beginning with test

def test_heading_zero():
    robot = Pose2D(0, 0, 0)
    heading = robot.heading_vector()
    np.testing.assert_allclose(heading, [1, 0], atol=1e-10)

def test_heading_ninety_degrees():
    robot = Pose2D(0, 0, np.pi / 2)
    heading = robot.heading_vector()
    np.testing.assert_allclose(heading, [0, 1], atol=1e-10)

def test_heading_half_turn():
    robot = Pose2D(0, 0, np.pi)
    heading = robot.heading_vector()
    np.testing.assert_allclose(heading, [-1, 0], atol=1e-10)

def test_heading_unit_length():
    robot = Pose2D(0, 0, np.pi / 4)
    heading = robot.heading_vector()
    length = np.linalg.norm(heading)
    np.testing.assert_allclose(length, 1.0, atol=1e-10)

def test_heading_independent_of_position():
    np.testing.assert_allclose(Pose2D(0, 0, np.pi / 4).heading_vector(),
                                Pose2D(3, -2, np.pi / 4).heading_vector(),
                                atol=1e-10) 