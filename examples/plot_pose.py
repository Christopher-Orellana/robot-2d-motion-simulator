# Import core libraries
import numpy as np
import matplotlib.pyplot as plt
from src.robot_sim.pose import Pose2D

# Create 3 robots
robots = [Pose2D(1, 1, 0), Pose2D(3, 1, np.pi / 2), Pose2D(2, 2, np.pi)]

fig, ax = plt.subplots()
ax.set_xlim(0, 4)
ax.set_ylim(0,3)
ax.set_aspect("equal")
ax.grid(True)
ax.set_xlabel("World x (m)")
ax.set_ylabel("World Y (m)")
for robot in robots:
    heading = robot.heading_vector()
    left_direction = np.array([-heading[1], heading[0]])
    ax.plot(robot.x, robot.y, "bo")
    ax.annotate(
        "",
        xy=(robot.x + left_direction[0], robot.y + left_direction[1]),
        xytext=(robot.x, robot.y),
        arrowprops={"arrowstyle": "->", "color": "green"},
        )
    ax.annotate(
        "",
        xy=(robot.x + heading[0], robot.y + heading[1]),
        xytext=(robot.x, robot.y),
        arrowprops={"arrowstyle": "->", "color": "red"},
        )
plt.show()

