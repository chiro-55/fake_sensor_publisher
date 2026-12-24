import rclpy
import random
from rclpy.node import Node
from std_msgs.msg import Float32


class FakeSensorNode(Node):

    def __init__(self):
        super().__init__('fake_sensor_node')
        self.timer = self.create_timer(1.0, self.publish_temperature)
        self.publisher = self.create_publisher(Float32, 'temperature', 10)

    def publish_temperature(self):
        temperature = round(random.uniform(20.0, 30.0), 1)
        msg = Float32()
        msg.data = temperature
        self.publisher.publish(msg)
        self.get_logger().info(f'Temperature: {temperature:.1f} °C')


def main(args=None):
    rclpy.init(args=args)

    node = FakeSensorNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
