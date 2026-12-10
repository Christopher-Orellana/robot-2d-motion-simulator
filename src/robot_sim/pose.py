# Essential libraries
import numpy as np

# Create a class to represent position in meters and orientation in radians
class Pose2D:
    def __init__(self, x, y, theta):
        self.x = x
        self.y = y
        self.theta = theta

    def heading_vector(self):
        return np.array([np.cos(self.theta), np.sin(self.theta)])


