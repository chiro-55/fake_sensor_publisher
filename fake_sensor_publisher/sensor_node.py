import random

from rcl_interfaces.msg import SetParametersResult
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class FakeSensorNode(Node):

    def __init__(self):
        super().__init__('fake_sensor_node')

        self.declare_parameter('min_temperature', 20.0)  # 最低温度のパラメータ
        self.declare_parameter('max_temperature', 30.0)  # 最高温度のパラメータ
        self.declare_parameter('publish_interval', 1.0)  # 周期のパラメータ

        publish_interval = self.get_parameter('publish_interval').value
        self.timer = self.create_timer(
            publish_interval, self.publish_temperature
        )

        self.publisher = self.create_publisher(
            Float32,
            'temperature',
            10
        )
        self.add_on_set_parameters_callback(self.validate_parameters)
        self.add_post_set_parameters_callback(self.update_timer)

    # 不正なパラメータの変更を拒否
    def validate_parameters(self, parameters):
        min_temp = self.get_parameter('min_temperature').value
        max_temp = self.get_parameter('max_temperature').value

        for parameter in parameters:
            if parameter.name == 'min_temperature':
                min_temp = parameter.value
            elif parameter.name == 'max_temperature':
                max_temp = parameter.value
            elif parameter.name == 'publish_interval':
                publish_interval = parameter.value

        if min_temp >= max_temp:
            return SetParametersResult(
                successful=False,
                reason='min_temperature must be less than max_temperature'
            )

        if publish_interval <= 0.0:
            return SetParametersResult(
                successful=False,
                reason='publish_interval must be greater than 0'
            )

        return SetParametersResult(successful=True)

    def update_timer(self, parameters):
        for parameter in parameters:
            if parameter.name == 'publish_interval':
                self.timer.cancel()
                self.timer = self.create_timer(
                    parameter.value,
                    self.publish_temperature
                )

    def publish_temperature(self):
        min_temp = self.get_parameter('min_temperature').value
        max_temp = self.get_parameter('max_temperature').value
        temperature = round(random.uniform(min_temp, max_temp), 1)
        msg = Float32()
        msg.data = temperature
        self.publisher.publish(msg)
        self.get_logger().info(
            f'Temperature: {temperature:.1f} °C'
        )


def main(args=None):
    rclpy.init(args=args)
    node = FakeSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
