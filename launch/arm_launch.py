import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    package_name = 'planer_arm'
    
    # Path to the config file
    config_file = os.path.join(
        get_package_share_directory(package_name),
        'config',
        'arm.YAML'
    )

    # Joint State Publisher Node
    joint_state_pub_node = Node(
        package=package_name,
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen'
    )

    # FK Solver Node
    fk_solver_node = Node(
        package=package_name,
        executable='fk_solver',
        name='fk_solver',
        parameters=[config_file],
        output='screen'
    )

    # Static Transform Broadcaster for base_link (if needed, but usually it's the root)
    # The fk_solver already broadcasts from base_link to joint_1

    return LaunchDescription([
        joint_state_pub_node,
        fk_solver_node
    ])
