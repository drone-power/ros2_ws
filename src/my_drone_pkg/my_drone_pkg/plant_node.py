import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class Simulator(Node):
    def __init__(self):
        super().__init__("simulator")
        self.declare_parameter("mass", 1.0)
        self.declare_parameter("frm", 200.0)

        self.publisher_ = self.create_publisher(Float64, "height", 10)
        self.publisher2_ = self.create_publisher(Float64, "velocity", 10)
        self.sub = self.create_subscription(Float64, "force", self.listener_callback, 10)
        self.timer_period = 0.01

        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        self.z = 0.0
        self.zv = 0.0
        self.za = -9.81
        self.f = 0.0
        self.mass = self.get_parameter("mass").value
        self.frm = self.get_parameter("frm").value

        self.gr = True

    def timer_callback(self):
        self.zv += self.za*self.timer_period+self.f/self.mass*self.timer_period
        self.z += self.zv*self.timer_period
        if self.z <= 0.0:
            self.z = 0.0
            self.zv = 0.0
            if self.gr:
                self.get_logger().info('Touch the ground')
                self.gr = False
        else:
            self.gr = True

        msg = Float64()
        msg.data = self.z
        self.publisher_.publish(msg)
        #self.get_logger().info('Publishing: Cor "%f"' % msg.data)

        msg2 = Float64()
        msg2.data = self.zv
        self.publisher2_.publish(msg2)
        #self.get_logger().info('Publishing: Vel "%f"' % msg2.data)
    
    def listener_callback(self, msg):
        self.f = msg.data
        if self.f <= 0.0:
            self.f = 0.0
        elif self.f >= self.frm:
            self.f = self.frm
        #self.get_logger().info('write: "%f"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    simulator = Simulator()
    try:
        rclpy.spin(simulator)
    except KeyboardInterrupt:
        pass
    finally:
        simulator.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()