# Import core libraries
import numpy as np
import matplotlib.pyplot as plt
from src.robot_sim.pose import Pose2D

# Create robot at (2, 1) facing 45 degrees
robot = Pose2D(2, 1, np.pi / 2)
heading = robot.heading_vector()

fig, ax = plt.subplots() 
plt.plot(robot.x, robot.y, "bo")
ax.set_xlim(0, 4)
ax.set_ylim(0,3)
ax.set_aspect("equal")
ax.grid(True)
ax.annotate(
    "",
    xy=(robot.x + heading[0], robot.y + heading[1]),
    xytext=(robot.x, robot.y),
    arrowprops={"arrowstyle": "->", "color": "red"},
    )
plt.show()