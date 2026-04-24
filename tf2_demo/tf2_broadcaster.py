import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
import math

class RobotTF2Broadcaster(Node):
    def __init__(self):
        super().__init__('tf2_broadcaster')
        self._broadcaster = TransformBroadcaster(self)
        self._timer = self.create_timer(0.1, self.broadcast_transform)
        self._angle = 0.0
        self.get_logger().info('TF2 Broadcaster pret !')

    def broadcast_transform(self):
        # Transform base → bras
        t1 = TransformStamped()
        t1.header.stamp = self.get_clock().now().to_msg()
        t1.header.frame_id = 'world'
        t1.child_frame_id = 'robot_base'
        t1.transform.translation.x = 0.0
        t1.transform.translation.y = 0.0
        t1.transform.translation.z = 0.0
        t1.transform.rotation.w = 1.0
        self._broadcaster.sendTransform(t1)

        # Transform bras → effecteur (rotation)
        t2 = TransformStamped()
        t2.header.stamp = self.get_clock().now().to_msg()
        t2.header.frame_id = 'robot_base'
        t2.child_frame_id = 'end_effector'
        t2.transform.translation.x = math.cos(self._angle) * 0.5
        t2.transform.translation.y = math.sin(self._angle) * 0.5
        t2.transform.translation.z = 0.5
        t2.transform.rotation.z = math.sin(self._angle / 2)
        t2.transform.rotation.w = math.cos(self._angle / 2)
        self._broadcaster.sendTransform(t2)

        self._angle += 0.05
        if self._angle > 2 * math.pi:
            self._angle = 0.0

def main():
    rclpy.init()
    node = RobotTF2Broadcaster()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
