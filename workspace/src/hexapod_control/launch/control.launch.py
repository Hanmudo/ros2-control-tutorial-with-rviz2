from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import TimerAction
import xacro
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    config_path = os.path.join(
        get_package_share_directory('hexapod_control'),
        'config',
        'hexapod_controllers.yaml'
    )

    xacro_path = os.path.join(
        get_package_share_directory('hexapod_robot_description'),
        'urdf',
        'phantomX_model.xacro'
    )
    
    # Generate URDF from Xacro
    robot_description_urdf = xacro.process_file(xacro_path).toxml()

    # 1. Start controller manager (ros2_control)
    controller_manager_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[robot_description_urdf, config_path],
        output='screen',
    )

    # 2. Load joint_state_broadcaster
    load_joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager'],
        output='screen'
    )

    # 3. Laad je eigen controller (bijv. hexapod_controller)
    load_hexapod = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['hexapod_controller', '--controller-manager', '/controller_manager'],
        output='screen'
    )

    return LaunchDescription([
        controller_manager_node,
        TimerAction(period=3.0, actions=[load_joint_state_broadcaster, load_hexapod])  # wacht even tot controller_manager klaar is
    ])
