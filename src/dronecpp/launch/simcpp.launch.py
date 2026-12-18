from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    target_arg = DeclareLaunchArgument('target', default_value='200.0')
    target = LaunchConfiguration('target')
    mass_arg = DeclareLaunchArgument('mass', default_value='1.0')
    mass = LaunchConfiguration('mass')
    frm_arg = DeclareLaunchArgument('frm', default_value='200.0')
    frm = LaunchConfiguration('frm')
    kp_arg = DeclareLaunchArgument('kp', default_value='9.670')
    kp = LaunchConfiguration('kp')
    kd_arg = DeclareLaunchArgument('kd', default_value='4.721')
    kd = LaunchConfiguration('kd')
    kp2_arg = DeclareLaunchArgument('kp2', default_value='0.00175')
    kp2 = LaunchConfiguration('kp2')
    kd2_arg = DeclareLaunchArgument('kd2', default_value='0.40611')
    kd2 = LaunchConfiguration('kd2')


    plant_node = Node(package='dronecpp', executable='plant_node', output='screen', parameters=[
        {'mass': ParameterValue(mass, value_type=float),
         'frm': ParameterValue(frm, value_type=float),}],)
    sensor_node = Node(package='dronecpp', executable='sensor_node', output='screen')
    predictor_node = Node(package='dronecpp', executable='predictor_node', output='screen', parameters=[
        {'mass': ParameterValue(mass, value_type=float),}],)
    pid_node = Node(package='dronecpp', executable='pid_node', output='screen', parameters=[
        {'target': ParameterValue(target, value_type=float),
         'mass': ParameterValue(mass, value_type=float),
         'frm': ParameterValue(frm, value_type=float),
         'kp': ParameterValue(kp, value_type=float),
         'kd': ParameterValue(kd, value_type=float),
         'kp2': ParameterValue(kp2, value_type=float),
         'kd2': ParameterValue(kd2, value_type=float),}],)
    return LaunchDescription([target_arg, mass_arg, frm_arg, kp_arg, kd_arg, kp2_arg, kd2_arg, plant_node, sensor_node, pid_node, predictor_node,])