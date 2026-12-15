import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32

class HeightPublisher(Node):
    def __init__(self):
        super().__init__("height_publisher")
        self.publisher_ = self.create_publisher(Float32, "height", 10)
        self.publisher2_ = self.create_publisher(Float32, "velocity", 10)
        self.timer_period = 0.01

        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        self.z = 0.0
        self.zv = 1.0

    def timer_callback(self):
        self.z += self.zv*self.timer_period
        msg = Float32()
        msg.data = self.z
        self.publisher_.publish(msg)
        #self.get_logger().info('Publishing: Cor "%f"' % msg.data)

        msg2 = Float32()
        msg2.data = self.zv
        self.publisher2_.publish(msg2)
        #self.get_logger().info('Publishing: Vel "%f"' % msg2.data)

def main(args=None):
    rclpy.init(args=args)
    height_publisher = HeightPublisher()
    try:
        rclpy.spin(height_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        height_publisher.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()