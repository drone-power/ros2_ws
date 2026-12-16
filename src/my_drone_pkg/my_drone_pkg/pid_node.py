import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class PID(Node):
    def __init__(self):
        super().__init__("pid")
        self.declare_parameter("target", 200.0)
        self.declare_parameter("mass", 1.0)
        self.declare_parameter("frm", 200.0)
        self.declare_parameter("kp", 9.670)
        self.declare_parameter("kd", 4.721)
        self.declare_parameter("kp2", 0.00175)
        self.declare_parameter("kd2", 0.40611)

        self.publisher_ = self.create_publisher(Float64, "force", 10)
        self.sub = self.create_subscription(Float64, "sensor_height", self.listener_callback, 10)
        self.sub2 = self.create_subscription(Float64, "sensor_velocity", self.listener_callback_2, 10)
        
        self.timer_period = 0.02
        
        self.timer = self.create_timer(self.timer_period, self.timer_callback)


        self.target = self.get_parameter("target").value

        self.h = 0.0
        self.v = 0.0
        self.g = 9.81

        self.mass = self.get_parameter("mass").value

        self.kp = self.get_parameter("kp").value
        self.kd = self.get_parameter("kd").value
        self.kp2 =self.get_parameter("kp2").value
        self.kd2 = self.get_parameter("kd2").value

        self.frm = self.get_parameter("frm").value

        self.alpha = 0.2
        self.beta = 0.05

    def listener_callback(self, msg):
        self.h = self.h*(1.0-self.alpha) + msg.data*self.alpha
    #self.get_logger().info('write: "%f"' % msg.data)
    def listener_callback_2(self, msg):
        self.v = self.v*(1.0-self.beta) + msg.data*self.beta
    #self.get_logger().info('write: "%f"' % msg.data)
    def timer_callback(self):
        d = self.target-self.h
        fr = self.kp*d-self.kd*self.v+self.g*self.mass-self.kp2*d**2-self.kd2*self.v**2
        if fr <= 0.0:
            fr = 0.0
        elif fr >= self.frm:
            fr = self.frm
        self.v += (fr/self.mass - self.g)*self.timer_period
        self.h += self.v*self.timer_period
        msg = Float64()
        msg.data = fr
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    pid = PID()
    try:
        rclpy.spin(pid)
    except KeyboardInterrupt:
        pass
    finally:
        pid.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()