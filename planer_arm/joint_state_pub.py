import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

import math


class jointState(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')

        self.publisher = self.create_publisher(JointState, '/joint_state', 10)

        self.get_logger().info("Joint State Publisher has been Started")
        self.create_timer(0.1, self.joint_publisher)
        self.start_time = self.get_clock().now()

    

    def joint_publisher(self):
        msg = JointState()
        current_time = self.get_clock().now()
        t = (current_time - self.start_time).nanoseconds / 1e9

        msg.header.stamp = current_time.to_msg()

        msg.name = ['joint_1', 'joint_2']
        theta1 = math.sin(t)
        theta2 = math.cos(t)
        msg.position = [theta1, theta2]

        self.publisher.publish(msg)

def main():
    rclpy.init()
    state_node = jointState()
    rclpy.spin(state_node)
    state_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()