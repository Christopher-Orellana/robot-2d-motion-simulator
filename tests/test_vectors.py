import numpy as np
from src.robot_sim.vectors import displacement
from src.robot_sim.vectors import distance_between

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

def test_distance_between_positions():
    db = distance_between(np.array([1, 2]), np.array([4, 6]))
    np.testing.assert_allclose(db, 5.0)

def test_distance_reverse_direction():
    db = distance_between(np.array([4, 6]), np.array([1, 2]))
    np.testing.assert_allclose(db, 5.0)

def test_distance_same_position():
    db = distance_between(np.array([2, -1]), np.array([2, -1]))
    np.testing.assert_allclose(db, 0.0)