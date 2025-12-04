import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Move(Node):
    def __init__(self):
        super().__init__('move_node')
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.move)

    def move(self):
        msg = Twist()
        msg.linear.x = 0.2
        self.pub.publish(msg)

rclpy.init()
node = Move()
rclpy.spin(node)
