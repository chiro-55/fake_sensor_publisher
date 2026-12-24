import rclpy
import random
from rclpy.node import Node


class FakeSensorNode(Node):

    def __init__(self):
        super().__init__('fake_sensor_node')
        self.timer = self.create_timer(1.0, self.publish_temperature)

    def publish_temperature(self):
        temperature = random.uniform(20.0, 30.0)
        self.get_logger().info(f'Temperature: {temperature:.1f} ℃ ')


def main(args=None):
    rclpy.init(args=args)

    node = FakeSensorNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
