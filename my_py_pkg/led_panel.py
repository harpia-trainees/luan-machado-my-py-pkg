import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import LedPanelState
from my_robot_interfaces.srv import SetLed

class LEDPanelNode(Node):
    def __init__(self):
        super().__init__("led_panel")
        self.led_states_ = [0, 0, 0]
        self.publisher_ = self.create_publisher(LedPanelState, "led_panel_state", 10)
        self.timer_ = self.create_timer(1, self.publish_led_states)
        self.server_ = self.create_service(SetLed, "set_led", self.callback_set_led)
        self.get_logger().info("LED panel node has been started.")

    def publish_led_states(self):
        msg = LedPanelState()
        msg.led_states = self.led_states_
        self.publisher_.publish(msg)
        pass

    def callback_set_led(self, request, response):
        if request.led_number != 3 or request.state not in [0, 1]:
            response.success = False
        else:
            self.led_states_[request.led_number - 1] = request.state
            response.success = True
        return response

def main(args=None):
    rclpy.init(args=args)
    node = LEDPanelNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()