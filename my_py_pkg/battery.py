#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed
from functools import partial

class SetLedClient(Node):
    def __init__(self):
        super().__init__("set_led_client")
        self.client_ = self.create_client(SetLed, "set_led")
        self.battery_level_ = "full"
        self.timer_ = self.create_timer(4, self.publish_set_led)

    def call_set_led_service(self, led_number, state):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("Service 'set_led' not available, waiting...")

        request = SetLed.Request()
        request.led_number = led_number
        request.state = state

        future = self.client_.call_async(request)
        future.add_done_callback(partial(self.callback_call_set_led, request = request))

    def callback_call_set_led(self, future, request):
        response = future.result()
        self.get_logger().info(f"Result of setting LED {request.led_number} to state {request.state}: {response.success}")

    def publish_set_led(self):
        if self.battery_level_ == "full":
            self.call_set_led_service(3, 1)
            self.destroy_timer(self.timer_)
            self.timer_ = self.create_timer(6, self.publish_set_led)
            self.battery_level_ = "empty"
        else:
            self.call_set_led_service(3, 0)
            self.destroy_timer(self.timer_)
            self.timer_ = self.create_timer(4, self.publish_set_led)
            self.battery_level_ = "full"


def main(args=None):
    rclpy.init(args=args)
    node = SetLedClient()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()