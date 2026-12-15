1D vertical control simulation in ROS 2

plant_node -> /height,/velocity -> sensor_node -> /sensor_height,/sensor_velocity -> pid_node -> /force -> plant_node

|name | type| pub | sub | frequency |
| --- | --- | --- | --- | --- |
|height|Float32|plant_node|sensor_node| 100 Hz |
|velocity|Float32|plant_node|sensor_node| 100 Hz |
|sensor_height|Float32|sensor_node|pid_node| 5 Hz |
|sensor_velocity|Float32|sensor_node|pid_node| 5 Hz |
|force|Float32|pid_node|plant_node| 50 Hz |

A nonlinear PD controller with quadratic error/velocity terms and gravity feedforward is used in pid_node.
sensor_node adds Gaussian noise and publishes at its own timer rate.
pid_node applies EMA blending (alpha, beta) to incoming measurements and predicts h, v between sensor updates via Euler integration.

Defaults (may be tuned): kp=9.670, kd=4.721, kp2=0.00175, kd2=0.40611, mass=1.0, g=9.81, frm=200.0, target=200.0, alpha=0.2, beta=0.05.

Structure:
my_drone_pkg/plant_node.py, sensor_node.py, pid_node.py, launch/sim.launch.py

Build and run:
colcon build --symlink-install
source install/setup.bash
ros2 launch my_drone_pkg sim.launch.py

Prerequisites: Ubuntu 22.04 (WSL2), ROS 2 Humble, colcon.

TODO: 3D PX4 Gazebo C++
                dry, 16.12.2026