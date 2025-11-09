import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RadarSubscriber(Node):
    def __init__(self):
        super().__init__('radar_subscriber') # Инициализация узла
        self.subscription = self.create_subscription(String,'radar_data', self.listener_callback,10)
    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}') 

def main(args=None):
    rclpy.init(args=args)
    node = RadarSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()