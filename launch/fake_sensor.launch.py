from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    publisher_node = Node(
        package='fake_sensor_publisher',
        executable='fake_sensor_node',
        name='fake_sensor_node',
        output='screen',
        parameters=[{
            'min_temperature': 15.0,
            'max_temperature': 35.0,
            'publish_interval': 2.0
        }]
    )

    subscriber_node = Node(
        package='fake_sensor_publisher',
        executable='temperature_subscriber',
        name='temperature_subscriber',
        output='screen'
    )

    return LaunchDescription([
        publisher_node, subscriber_node
    ])
