import numpy as np

def displacement(start: np.ndarray, end: np.ndarray) -> np.ndarray:
    """ Calculates displacement from the numpy arrays with the same coordinate frame
      of shape (2,) containing [x, y] position in meters and outputs an 
      displacement array of shape (2,) containing [dx, dy] in meters"""

    return end - start

def distance_between(start: np.ndarray, end: np.ndarray) -> float:
    """ Calculates displacement vector length using a straight
        line distance in meters with both positions in the same 
        coordinate frame"""
    displacement_vec = displacement(start, end)
    return np.linalg.norm(displacement_vec)
