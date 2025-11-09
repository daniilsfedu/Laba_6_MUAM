import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RadarPublisher(Node):
    def __init__(self):
        super().__init__('radar_publisher') 
        self.publisher_ = self.create_publisher(String, 'radar_data', 10) 
        self.timer = self.create_timer(1.0, self.timer_callback) 
        self.counter = 0
    def timer_callback(self):
        msg = String() 
        msg.data = f'Radar Signal: {self.counter}' 
        self.publisher_.publish(msg) 
        self.get_logger().info(f'Publishing: {msg.data}') 
        self.counter += 1

def main(args=None):
    rclpy.init(args=args) 
    node = RadarPublisher() 
    rclpy.spin(node) 
    rclpy.shutdown() 
if __name__ == '__main__':
    main()