from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    plant_node = Node(package='my_drone_pkg', executable='plant_node', output='screen')
    sensor_node = Node(package='my_drone_pkg', executable='sensor_node', output='screen')
    pid_node = Node(package='my_drone_pkg', executable='pid_node', output='screen')
    return LaunchDescription([plant_node, sensor_node, pid_node])