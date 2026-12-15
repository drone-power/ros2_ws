import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
import random

class Sensor(Node):
    def __init__(self):
        super().__init__("sensor")
        self.sub = self.create_subscription(Float32, "height", self.listener_callback, 10)
        self.sub2 = self.create_subscription(Float32, "velocity", self.listener_callback_2, 10)

        self.pub = self.create_publisher(Float32, "sensor_height", 10)
        self.pub2 = self.create_publisher(Float32, "sensor_velocity", 10)

        self.h = None
        self.v = None

        self.timer_period = 0.2
        self.timer = self.create_timer(self.timer_period, self.timer_callback)

    def listener_callback(self, msg):
        self.h = msg.data
        #self.get_logger().info('write: "%f"' % msg.data)
    
    def listener_callback_2(self, msg):
        self.v = msg.data
        #self.get_logger().info('write: "%f"' % msg.data)

    def timer_callback(self):
        if self.h is None:
            self.get_logger().info('write true h: "%s"' % "None")
        else:
            self.get_logger().info('write true h: "%f"' % self.h)
            msg = Float32()
            msg.data = random.gauss(self.h, 0.1+abs(self.h*0.02))
            self.pub.publish(msg)
        
        if self.v is None:
            self.get_logger().info('write true v: "%s"' % "None")
        else:
            self.get_logger().info('write true v: "%f"' % self.v)
            msg2 = Float32()
            msg2.data = random.gauss(self.v, 0.1+abs(self.v*0.02))
            self.pub2.publish(msg2)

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