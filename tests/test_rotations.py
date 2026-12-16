import numpy as np
from src.robot_sim.rotations import rotation_matrix

def test_rotation_zero():
    np.testing.assert_allclose(rotation_matrix(0), np.eye(2), atol=1e-10)

def test_rotation_ninety_degrees():
    rotated_vector = rotation_matrix(np.pi / 2) @ np.array([1, 0])
    np.testing.assert_allclose(rotated_vector, np.array([0, 1]), atol= 1e-10)

def test_rotation_ninety_degrees_left_axis():
    rotated_vector = rotation_matrix(np.pi / 2) @ np.array([0, 1])
    np.testing.assert_allclose(rotated_vector, np.array([-1, 0]), atol= 1e-10)

def test_rotation_preserves_length():
    vec = np.array([3, 4])
    rotated_vec = rotation_matrix(np.pi / 4) @ vec
    np.testing.assert_allclose(np.linalg.norm(rotated_vec), np.linalg.norm(vec))

def test_rotation_round_trip():
    vec = np.array([2, -3])
    R = rotation_matrix(np.pi / 3)
    rotated_vec = R @ vec
    rec_vec = R.T @ rotated_vec
    np.testing.assert_allclose(rec_vec, vec, atol=1e-10)