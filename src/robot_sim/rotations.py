import numpy as np

def rotation_matrix(theta: float) -> np.ndarray:
    """Returns the 2x2 matrix mapping robot-frame directions to world-frame directions
    Theta is the robot's counterclockwise heading from the world +x, in radians."""
    return np.array([[np.cos(theta), -np.sin(theta)],[np.sin(theta), np.cos(theta)]])
    