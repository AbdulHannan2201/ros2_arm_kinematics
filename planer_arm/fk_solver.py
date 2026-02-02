import rclpy 
from rclpy.node import Node 
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math

class FK_Solver(Node):
    def __init__(self):
        super().__init__('fk_solver')
        self.get_logger().info("started Fk solver Node")

        self.subscription = self.create_subscription(JointState, '/joint_state', self. sub_callback, 10)

        self.tf_boradcast = TransformBroadcaster(self)

        self.declare_parameter('l1', 1.0)
        self.declare_parameter('l2', 0.7)

        self.l1 = self.get_parameter('l1').value
        self.l2 = self.get_parameter('l2').value    
        
    def sub_callback(self, msg):
        try:
            idx1 = msg.name.index('joint_1')
            idx2 = msg.name.index('joint_2')
        except ValueError:
            self.get_logger().error('Joint not found')
            return

        theta1 = msg.position[idx1]
        theta2 = msg.position[idx2]

        now = self.get_clock().now().to_msg()

        t1 = TransformStamped()
        t1.header.stamp = now
        t1.header.frame_id = 'base_link'
        t1.child_frame_id = 'joint_1'

        t1.transform.translation.x = 0.0
        t1.transform.translation.y = 0.0
        t1.transform.translation.z = 0.0

        t1.transform.rotation.z = math.sin(theta1/2)
        t1.transform.rotation.w = math.cos(theta1/2)

        t2 = TransformStamped()
        t2.header.stamp = now
        t2.header.frame_id = 'joint_1'
        t2.child_frame_id = 'joint_2'

        t2.transform.translation.x = self.l1
        t2.transform.translation.y = 0.0
        t2.transform.translation.z = 0.0

        t2.transform.rotation.z = math.sin(theta2/2)
        t2.transform.rotation.w = math.cos(theta2/2)

        t3 = TransformStamped()
        t3.header.stamp = now
        t3.header.frame_id = 'joint_2'
        t3.child_frame_id = 'end_effector'

        t3.transform.translation.x = self.l2
        t3.transform.translation.y = 0.0
        t3.transform.translation.z = 0.0

        t3.transform.rotation.w = 0.0

        self.tf_boradcast.sendTransform([t1, t2, t3])

def main():
    rclpy.init()
    fk_node = FK_Solver()
    rclpy.spin(fk_node)
    fk_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()