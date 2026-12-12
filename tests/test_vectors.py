import numpy as np
from src.robot_sim.vectors import displacement

def test_displacement_between_positions():
    start = np.array([1, 1])
    end = np.array([3, 2])
    np.testing.assert_allclose(displacement(start, end), np.array([2, 1]))

def test_displacement_reverse_direction():
    start = np.array([3, 2])
    end = np.array([1, 1])
    np.testing.assert_allclose(displacement(start, end), np.array([-2, -1]))

def test_displacement_same_position():
    start = np.array([2, -1])
    end = np.array([2, -1])
    np.testing.assert_allclose(displacement(start, end), np.array([0, 0]))