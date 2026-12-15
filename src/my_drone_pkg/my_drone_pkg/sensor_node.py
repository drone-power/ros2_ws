import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32

class Sensor(Node):
    def __init__(self):
        super().__init__("sensor")
        self.sub = self.create_subscription(Float32, "height", self.listener_callback, 10)

        self.h = None

        self.timer_period = 0.2
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

    def listener_callback(self, msg):
        self.h = msg.data
        #self.get_logger().info('write: "%f"' % msg.data)

    def timer_callback(self):
        if self.h is None:      
            self.get_logger().info('write: "%s"' % "None")
        else:
            self.get_logger().info('write: "%f"' % self.h)

def main(args=None):
    rclpy.init(args=args)
    sensor = Sensor()
    try:
        rclpy.spin(sensor)
    except KeyboardInterrupt:
        pass
    finally:
        sensor.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()