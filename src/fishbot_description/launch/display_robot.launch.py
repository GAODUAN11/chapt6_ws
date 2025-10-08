import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import Command, LaunchConfiguration

def generate_launch_description():
    urdf_package_path = get_package_share_directory('fishbot_description')
    default_urdf_path = urdf_package_path + '/urdf/first_robot.urdf'
    default_rviz_path = urdf_package_path + '/config/display_robot_model.rviz'


    # 声明URDF文件路径参数
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
        'urdf_file', 
        default_value=default_urdf_path,
        description='加载的模型文件路径'
    )
    
    # 机器人状态发布器节点 - 使用Command正确处理LaunchConfiguration
    action_robot_state_publisher = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': Command(['xacro ', LaunchConfiguration('urdf_file')])
        }]
    )

    # 关节状态发布器节点
    action_joint_state_publisher = launch_ros.actions.Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen',
    )

    # RViz2节点
    action_rviz2 = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', default_rviz_path]
    )

    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        action_robot_state_publisher,
        action_joint_state_publisher,
        action_rviz2
    ])




#import launch
#import launch_ros
#from ament_index_python.packages import get_package_share_directory

#def generate_launch_description():
#    urdf_package_path = get_package_share_directory('fishbot_description')
#    urdf_file_path = urdf_package_path + '/urdf/first_robot.urdf'
    
#    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(
#        'urdf_file', default_value=urdf_file_path,
#        description='加载的模型文件路径')
    
#    action_robot_state_publisher = launch_ros.actions.Node(
#        package='robot_state_publisher',
#        executable='robot_state_publisher',
#        name='robot_state_publisher',
#        output='screen',
#        parameters=[{'robot_description': open(launch.substitutions.LaunchConfiguration('urdf_file')).read()}]
#    )

#    action_joint_state_publisher = launch_ros.actions.Node(
#        package='joint_state_publisher',
#        executable='joint_state_publisher',
#        name='joint_state_publisher',
#        output='screen',
#    )

#    action_rviz2 = launch_ros.actions.Node(
#        package='rviz2',
#        executable='rviz2',
#        name='rviz2',
#        output='screen',
#        arguments=['-d', urdf_package_path + '/rviz/first_robot.rviz']
#    )

#    return launch.LaunchDescription([
#        action_declare_arg_mode_path,
#        action_robot_state_publisher,
#        action_joint_state_publisher,
#        action_rviz2
#    ])