from launch import LaunchDescription
from launch_ros.actions import Node
import xacro
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    xacro_path = os.path.join(
        get_package_share_directory('hexapod_robot_description'),
        'urdf',
        'phantomX_model.xacro'
    )
    
    # Generate URDF from Xacro
    robot_description_urdf = xacro.process_file(xacro_path).toxml()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            parameters=[{'robot_description': robot_description_urdf}],
            output='screen'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', os.path.join(get_package_share_directory('hexapod_robot_description'), 'rviz', 'model.rviz')]
        )
    ])
