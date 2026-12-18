#!/usr/bin/env python3
# Indica que o arquivo deve ser executado utilizando Python 3.

import rclpy
# Importa a biblioteca cliente do ROS 2 para Python.

from rclpy.node import Node
# Importa a classe Node, utilizada para criar nós ROS 2.

from rclpy.parameter import Parameter
# Importa a classe Parameter, utilizada na tipagem do callback.

from example_interfaces.msg import String
# Importa o tipo de mensagem String, que será publicado no Topic.


class RobotNewsStationNode(Node):
    # Cria uma classe própria que herda da classe Node.
    # Esse Node será responsável por publicar notícias.

    def __init__(self):
        # Construtor da classe. É executado quando criamos o objeto.

        super().__init__("robot_news_station")
        # Inicializa a classe Node (classe-pai).
        # Define "robot_news_station" como o nome deste Node.

        self.declare_parameter("name", "R2-D2")
        # Declara o parâmetro "name", com valor padrão "R2-D2".
        # Esse parâmetro define o nome do robô utilizado nas mensagens.

        self.declare_parameter("timer_period", 0.5)
        # Declara o parâmetro "timer_period", com valor padrão 0.5.
        # Esse parâmetro define o intervalo entre as publicações.

        self.robot_name = self.get_parameter("name").value
        # Obtém o valor inicial do parâmetro "name".

        self.add_post_set_parameters_callback(self.parameters_callback)
        # Registra o callback que será chamado após alterações
        # bem-sucedidas nos parâmetros.

        self.publisher_ = self.create_publisher(String, "robot_news", 10)
        # Cria um Publisher.
        # String: tipo de mensagem que será publicada.
        # "robot_news": nome do Topic utilizado para comunicação.
        # 10: profundidade da fila (history depth).

        self.timer_ = self.create_timer(self.get_parameter("timer_period").value, self.publish_news)
        # Cria um Timer utilizando o período definido no parâmetro.
        # O método publish_news será chamado a cada intervalo configurado.

        self.get_logger().info("Robot News Station has been started.")
        # Exibe uma mensagem informativa no terminal indicando
        # que o Node foi iniciado.


    def publish_news(self):
        # Método responsável por publicar as mensagens.

        msg = String()
        # Cria uma nova mensagem do tipo String.

        msg.data = "Hi, this is " + self.robot_name + " bringing you the latest news!"
        # Define o conteúdo da mensagem.
        # O campo data armazena o texto que será enviado.

        self.publisher_.publish(msg)
        # Publica a mensagem no Topic "robot_news".
        # Os Subscribers inscritos nesse Topic poderão recebê-la.


    def parameters_callback(self, params: list[Parameter]):
        # Callback chamado após alterações bem-sucedidas nos parâmetros.

        for param in params:
            # Percorre a lista de parâmetros que foram alterados.

            if param.name == "name":
                self.robot_name = param.value
                self.get_logger().info(f"Parameter 'name' updated to {param.value}.")
                # Atualiza o nome do robô utilizado nas mensagens.

            elif param.name == "timer_period":
                self.timer_.cancel()
                self.timer_ = self.create_timer(param.value, self.publish_news)
                self.get_logger().info(f"Parameter 'timer_period' updated to {param.value}.")
                # Cancela o Timer atual e cria outro com o novo período.

        self.get_logger().info("Parameter values updated.")
        # Informa que os parâmetros foram atualizados.


def main(args=None):
    # Função principal do programa.

    rclpy.init(args=args)
    # Inicializa o contexto ROS 2.

    node = RobotNewsStationNode()
    # Cria uma instância do nosso Node.
    # Nesse momento, o construtor __init__ é executado.

    rclpy.spin(node)
    # Mantém o Node ativo e permite que o executor processe eventos.
    # É por meio dele que o Timer consegue chamar publish_news.
    # O programa permanece executando até ser interrompido.

    rclpy.shutdown()
    # Encerra o contexto ROS 2 após o término do spin.


if __name__ == "__main__":
    # Verifica se o arquivo está sendo executado diretamente.

    main()
    # Chama a função principal.
