import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer

class RobotTF2Listener(Node):
    def __init__(self):
        super().__init__('tf2_listener')
        self._buffer = Buffer()
        self._listener = TransformListener(self._buffer, self)
        self._timer = self.create_timer(1.0, self.get_transform)
        self.get_logger().info('TF2 Listener pret !')

    def get_transform(self):
        try:
            t = self._buffer.lookup_transform(
                'world',
                'end_effector',
                rclpy.time.Time()
            )
            x = t.transform.translation.x
            y = t.transform.translation.y
            z = t.transform.translation.z
            self.get_logger().info(
                f'end_effector -> world: X={x:.3f} Y={y:.3f} Z={z:.3f}'
            )
        except Exception as e:
            self.get_logger().warn(f'Transform non disponible: {e}')

def main():
    rclpy.init()
    node = RobotTF2Listener()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
