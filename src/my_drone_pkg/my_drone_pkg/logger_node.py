import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import os

class Logger(Node):
    def __init__(self):
        super().__init__("logger_csv")
        self.sub = self.create_subscription(Float64, "height", self.listener_callback, 10)
        self.sub2 = self.create_subscription(Float64, "velocity", self.listener_callback2, 10)
        self.sub3 = self.create_subscription(Float64, "sensor_height", self.listener_callback3, 10)
        self.sub4 = self.create_subscription(Float64, "sensor_velocity", self.listener_callback4, 10)
        self.sub5 = self.create_subscription(Float364, "force", self.listener_callback5, 10)

        self.timer_period = 0.05

        self.timer = self.create_timer(self.timer_period, self.timer_callback)

        self.h = None
        self.v = None
        self.sh = None
        self.sv = None
        self.fr = None

        self.t0 = self.get_clock().now().nanoseconds/1e9

        log_dir = os.path.expanduser("~/ros2_ws/logs")
        os.makedirs(log_dir, exist_ok=True)
        self.file_path = os.path.join(log_dir, "log.csv")
        self.file = open(self.file_path, "w", buffering=1)
        self.file.write("t;height;velocity;sensor_height;sensor_velocity;force;\n")

    def timer_callback(self):
        self.file.write(f"{self.get_clock().now().nanoseconds/1e9 - self.t0:.3f};")

        if self.h is not None:
            self.file.write(f"{self.h:.4f};")
        else:
            self.file.write("nan;")
        
        if self.v is not None:
            self.file.write(f"{self.v:.4f};")
        else:
            self.file.write("nan;")
            
        if self.sh is not None:
            self.file.write(f"{self.sh:.4f};")
        else:
            self.file.write("nan;")
        
        if self.sv is not None:
            self.file.write(f"{self.sv:.4f};")
        else:
            self.file.write("nan;")
        
        if self.fr is not None:
            self.file.write(f"{self.fr:.4f}\n")
        else:
            self.file.write("nan\n")
    
    def listener_callback(self, msg):
        self.h = msg.data
    
    def listener_callback2(self, msg):
        self.v = msg.data
    
    def listener_callback3(self, msg):
        self.sh = msg.data
    
    def listener_callback4(self, msg):
        self.sv = msg.data
    
    def listener_callback5(self, msg):
        self.fr = msg.data

    def close(self):
        self.file.close()


def main(args=None):
    rclpy.init(args=args)
    logger_csv = Logger()
    try:
        rclpy.spin(logger_csv)
    except KeyboardInterrupt:
        pass
    finally:
        logger_csv.close()
        logger_csv.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()