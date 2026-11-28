#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class MyCustomNode(Node):  # Modifique o nome da classe conforme a responsabilidade
    def __init__(self):
        super().__init__("node_name")  # Modifique o identificador do nó no grafo ROS 2


def main(args=None):
    rclpy.init(args=args)
    node = MyCustomNode()
    rclpy.spin(node)  # Mantém o nó ativo processando callbacks e temporizadores
    rclpy.shutdown()


if __name__ == "__main__":
    main()