# 2D Robot Motion & Coordinate Transformation Simulator

A learning project for building a tested 2D robotics simulator with Python and, later, C++.

## Current status

**Implemented:** robot pose representation, heading vectors, displacement and distance helpers, automated tests, and visualization of three robot poses with local coordinate axes.

**Planned:** rotation matrices, coordinate transformations, robot motion simulation, trajectory visualization, numerical error analysis, and a C++ geometry component.

## Project structure

```text
robot-2d-motion-simulator/
├── src/
│   └── robot_sim/
│       ├── __init__.py
│       ├── pose.py
│       └── vectors.py
├── tests/
│   ├── test_pose.py
│   └── test_vectors.py
├── examples/
│   └── plot_pose.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Coordinate conventions

- **World frame:** +x points right; +y points up.
- **Robot frame:** +x points forward; +y points left.
- **Position:** measured in meters.
- **Orientation (`theta`):** measured in radians, counterclockwise from world +x.
- **Heading:** a unit vector describing the direction the robot faces.
- **Displacement:** the change from a starting position to an ending position, expressed in the same coordinate frame.
- **Distance:** the length of the displacement vector, measured in meters.

## Setup and usage

Run all commands from the repository root using your project's Python environment.

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Run tests

```powershell
python -m pytest tests
```

### Display the robot poses

```powershell
python -m examples.plot_pose
```

The plot shows three predefined robot poses:

- **Blue dots:** robot positions.
- **Red arrows:** each robot's forward direction, local +x.
- **Green arrows:** each robot's left direction, local +y.

The axes show world coordinates in meters. Equal axis scaling preserves the displayed angles and relative lengths.
