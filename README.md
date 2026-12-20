# Curso ROS 2 Jazzy

Este repositório registra, em ordem cronológica, o desenvolvimento do curso de ROS 2, lembrando que nem todo o curso estará aqui no README, tentarei pôr o que me parece importante.
Também não irei mostrar passos feitos anteriormente, como mostrar uma criação de nó novo, apenas direi que criei aquele nó e dizer sua funcionalidade.

O desenvolvimento foi realizado com ROS 2 Jazzy em um container Docker, utilizando o VS Code para edição dos arquivos e terminais separados.

## Sumário

- [1. Criação do pacote Python](#1-criação-do-pacote-python)
- [2. Criação do primeiro Node](#2-criação-do-primeiro-node)
- [3. Implementação do Publisher](#3-implementação-do-publisher)
- [4. Implementação do Subscriber](#4-implementação-do-subscriber)
- [5. Comunicação entre Publisher e Subscriber](#5-comunicação-entre-publisher-e-subscriber)
- [6. Visualização da comunicação com rqt_graph](#6-visualização-da-comunicação-com-rqt_graph)
- [7. Execução simultânea de múltiplos Nodes e remapeamento](#7-execução-simultânea-de-múltiplos-nodes-e-remapeamento)
- [8. Atividade Prática 02: comunicação com tópicos e contador acumulador](#8-atividade-prática-02-comunicação-com-tópicos-e-contador-acumulador)
  - [8.1. Node `number_publisher`](#81-node-number_publisher)
  - [8.2. Node `number_counter`](#82-node-number_counter)
  - [8.3. Execução e verificação](#83-execução-e-verificação)
- [9. Implementação do Service Server](#9-implementação-do-service-server)
- [10. Implementação do Service Client sem OOP](#10-implementação-do-service-client-sem-oop)
- [11. Implementação do Service Client com OOP](#11-implementação-do-service-client-com-oop)
- [12. Criação do pacote de interfaces personalizadas](#12-criação-do-pacote-de-interfaces-personalizadas)
- [13. Criação e uso de uma Message personalizada](#13-criação-e-uso-de-uma-message-personalizada)
- [14. Criação de um Service personalizado](#14-criação-de-um-service-personalizado)
- [15. Atividade Prática 04: interfaces customizadas com Topic e Service](#15-atividade-prática-04-interfaces-customizadas-com-topic-e-service)
  - [15.1. Interfaces personalizadas](#151-interfaces-personalizadas)
  - [15.2. Node `led_panel`](#152-node-led_panel)
  - [15.3. Node `battery`](#153-node-battery)
  - [15.4. Compilação e execução](#154-compilação-e-execução)
- [16. Declaração e uso de Parâmetros em um Node Python](#16-declaração-e-uso-de-parâmetros-em-um-node-python)
- [17. Arquivos YAML de Parâmetros](#17-arquivos-yaml-de-parâmetros)
- [18. Callback de alteração de Parâmetros](#18-callback-de-alteração-de-parâmetros)
- [19. Alteração de Parâmetros em tempo de execução](#19-alteração-de-parâmetros-em-tempo-de-execução)
- [20. Criação do pacote de bringup](#20-criação-do-pacote-de-bringup)
- [21. Launch File em XML](#21-launch-file-em-xml)
- [22. Launch File em Python e inclusão em XML](#22-launch-file-em-python-e-inclusão-em-xml)
- [23. Nomes e remapeamentos no Launch File](#23-nomes-e-remapeamentos-no-launch-file)
- [24. Parâmetros no Launch File](#24-parâmetros-no-launch-file)
- [25. Namespaces](#25-namespaces)
- [26. Atividade Prática 06: orquestração multi-nó com Launch Files](#26-atividade-prática-06-orquestração-multi-nó-com-launch-files)
- [Atualização do registro](#atualização-do-registro)

## 1. Criação do pacote Python

O pacote `my_py_pkg` foi criado no workspace ROS 2 com o sistema de build `ament_python` e a dependência inicial `rclpy`.

```bash
cd /ros2_ws/src
ros2 pkg create my_py_pkg --build-type ament_python --dependencies rclpy
```

![Criação do pacote my_py_pkg](images/01-criacao-do-pacote.jpg)

## 2. Criação do primeiro Node

Foi criado o arquivo `my_first_node.py` no módulo Python interno do pacote. Nesse primeiro exemplo, foi implementado um Node mínimo para acompanhar sua inicialização e execução.

![Criação do arquivo Python](images/02-criacao-do-arquivo-python.jpg)

O executável `my_first_node_executable` foi registrado no `setup.py`.

![Primeiro código e configuração do pacote](images/03-primeiro-codigo-e-configuracao.jpg)

Após a compilação do pacote, o primeiro Node foi executado. A saída no terminal registra as mensagens produzidas durante a execução.

![Compilação inicial](images/04-compilacao-inicial.jpg)

![Execução do primeiro Node](images/05-execucao-do-primeiro-node.jpg)

## 3. Implementação do Publisher

Foi criado o arquivo `robot_news_station.py`, responsável pela publicação periódica de mensagens.

![Criação do arquivo do Publisher](images/06-criacao-do-publisher.jpg)

A implementação utiliza a classe `RobotNewsStationNode`, que herda de `Node`. O Publisher foi configurado com as seguintes características:

| Elemento | Configuração |
|---|---|
| Nome do Node | `robot_news_station` |
| Tipo de mensagem | `example_interfaces/msg/String` |
| Topic | `robot_news` |
| Profundidade da fila | `10` |
| Timer | `0,5 segundo` (aproximadamente 2 Hz) |
| Método de publicação | `publish_news()` |

O Timer agenda o método `publish_news()` a cada 0,5 segundo. A cada chamada, uma mensagem `String` é criada, seu campo `data` recebe o texto `Hi, this is R2-D2 bringing you the latest news!` e a mensagem é publicada no Topic `robot_news`.

Como o Publisher utiliza o tipo `String` de `example_interfaces`, essa dependência foi declarada no `package.xml`.

![Implementação do RobotNewsStationNode](images/07-implementacao-do-publisher.jpg)

![Dependência example_interfaces no package.xml](images/08-dependencia-no-package-xml.jpg)

O executável `robot_news_station_executable` foi adicionado ao `setup.py`, mantendo também o executável do primeiro Node.

![Registro do Publisher no setup.py](images/09-registro-do-publisher-no-setup.jpg)

Após essa alteração, o pacote foi recompilado.

## 4. Implementação do Subscriber

Em seguida, foi criado o arquivo `smartphone.py`, contendo a classe `SmartphoneNode`.

![Criação do arquivo smartphone.py](images/10-criacao-do-subscriber.jpg)

O Subscriber foi configurado para receber mensagens do tipo `String` no mesmo Topic `robot_news` utilizado pelo Publisher. O método `callback_receive_news()` trata as mensagens recebidas e exibe seu conteúdo no terminal.

O executável `smartphone_executable` também foi registrado no `setup.py`. Com isso, o pacote passou a contar com três executáveis: `my_first_node_executable`, `robot_news_station_executable` e `smartphone_executable`.

![Registro dos três executáveis no setup.py](images/11-registro-dos-tres-executaveis.jpg)

O pacote foi recompilado após o registro do Subscriber.

![Compilação com os três executáveis](images/12-compilacao-com-os-tres-executaveis.jpg)

## 5. Comunicação entre Publisher e Subscriber

O Publisher `robot_news_station` e o Subscriber `smartphone` foram executados simultaneamente em terminais separados. O Publisher passou a publicar mensagens periodicamente, enquanto o Subscriber recebia e exibia o conteúdo recebido pelo Topic `robot_news`.

![Publisher e Subscriber em execução](images/13-publisher-e-subscriber-em-execucao.jpg)

## 6. Visualização da comunicação com rqt_graph

Com os dois Nodes em execução, foi utilizado o `rqt_graph` para visualizar a comunicação estabelecida entre eles. Durante a inicialização, o terminal exibiu avisos relacionados ao acesso gráfico e ao driver AMD; a janela do `rqt_graph` foi aberta mesmo com esses avisos.

![Execução do rqt_graph junto aos processos](images/14-rqt-graph-e-processos.jpg)

O grafo apresentou o fluxo entre o Publisher, o Topic e o Subscriber:

```text
/robot_news_station  →  /robot_news  →  /smartphone
       Publisher            Topic          Subscriber
```

![Grafo inicial no rqt_graph](images/15-grafo-inicial-no-rqt-graph.jpg)

## 7. Execução simultânea de múltiplos Nodes e remapeamento

Na etapa seguinte, foram iniciadas seis instâncias simultâneas: três Publishers e três Subscribers. O argumento `__node` foi utilizado para atribuir nomes diferentes às instâncias. Além disso, o terceiro Publisher e o terceiro Subscriber foram direcionados para o Topic `robot_news_2`.

![Execução simultânea de múltiplos Nodes e remapeamento](images/16-execucao-multipla-de-nodes-e-remapeamento.jpg)

**Publishers:**

```bash
ros2 run my_py_pkg robot_news_station_executable --ros-args -r __node:=robot_1
ros2 run my_py_pkg robot_news_station_executable --ros-args -r __node:=robot_2
ros2 run my_py_pkg robot_news_station_executable --ros-args -r __node:=robot_3 -r robot_news:=robot_news_2
```

**Subscribers:**

```bash
ros2 run my_py_pkg smartphone_executable --ros-args -r __node:=smartphone_1
ros2 run my_py_pkg smartphone_executable --ros-args -r __node:=smartphone_2
ros2 run my_py_pkg smartphone_executable --ros-args -r __node:=smartphone_3 -r robot_news:=robot_news_2
```

O remapeamento `__node` altera o nome de cada instância sem modificar o código Python. O remapeamento `robot_news:=robot_news_2` altera o Topic utilizado pelos dois Nodes da terceira dupla.

A comunicação ficou organizada em dois grupos:

```text
robot_1 ──────┐                         ┌──── smartphone_1
              ├──── /robot_news ────────┤
robot_2 ──────┘                         └──── smartphone_2

robot_3 ─────────── /robot_news_2 ─────────── smartphone_3
```

Os dois Publishers conectados a `/robot_news` publicam no mesmo canal, e os dois Subscribers inscritos nesse Topic podem receber mensagens de ambos. Já `/robot_news_2` é utilizado pela terceira dupla, mantendo esse fluxo separado do primeiro.

![Grafo dos Nodes e tópicos remapeados no rqt_graph](images/17-rqt-graph-com-remapeamento.jpg)

## 8. Atividade Prática 02: comunicação com tópicos e contador acumulador

Nesta atividade, foi implementado um sistema com dois Nodes que se comunicam por meio de Topics. O primeiro Node publica periodicamente um valor inteiro fixo, enquanto o segundo recebe esse valor, acumula a soma e publica o resultado atualizado.

A atividade utiliza o tipo de mensagem `example_interfaces/msg/Int64` e estabelece o seguinte fluxo:

```text
/number_publisher  →  /number  →  /number_counter  →  /number_count
     Publisher          Topic        Subscriber/Publisher      Topic
```

### 8.1. Node `number_publisher`

Foi criado o Node `number_publisher`, responsável por publicar o valor inteiro `2` no Topic `number`. Para isso, foi utilizado um Publisher do tipo `Int64` e um Timer configurado para chamar o método `publish_number()` a cada segundo.

A cada chamada do método, uma mensagem `Int64` é criada, seu campo `data` recebe o valor `2` e a mensagem é publicada no Topic `number`.

![Código do Node number_publisher](images/19-codigo-number-publisher.jpg)

### 8.2. Node `number_counter`

Também foi criado o Node `number_counter`, que possui um Subscriber no Topic `number` e um Publisher no Topic `number_count`, ambos utilizando mensagens do tipo `Int64`.

A variável `contador` é inicializada com o valor `0`. Sempre que uma mensagem é recebida, o método `callback_number()` soma `msg.data` ao contador. Em seguida, uma nova mensagem `Int64` é criada com o total acumulado e publicada em `number_count`.

Dessa forma, como o Publisher envia o valor `2` a cada segundo, o contador aumenta em duas unidades a cada mensagem recebida.

![Código do Node number_counter](images/20-codigo-number-counter.jpg)

### 8.3. Execução e verificação

Os dois Nodes foram executados simultaneamente em terminais separados. Em um terceiro terminal, foi utilizado `ros2 topic echo /number_count` para acompanhar os valores publicados pelo contador.

```bash
ros2 run my_py_pkg number_publisher_executable
ros2 run my_py_pkg number_counter_executable
ros2 topic echo /number_count
```

Durante o trecho registrado, os valores observados foram `6`, `8`, `10`, `12`, `14`, `16`, `18` e `20`. A sequência confirma que o contador acumula o valor `2` recebido a cada publicação.

![Execução dos Nodes number_publisher e number_counter e monitoramento de number_count](images/18-execucao-number-publisher-counter.jpg)

## 9. Implementação do Service Server

Diferente dos Topics, em que um Publisher envia mensagens continuamente a quem estiver inscrito, um Service funciona no modelo de requisição e resposta: o Client envia uma Request e o Server devolve uma Response.

```text
Client  →  Request (a, b)  →  Server
Client  ←  Response (sum)  ←  Server
```

Foi criado o Node `add_two_ints_server`, responsável por oferecer o Service `add_two_ints`, que recebe dois números inteiros e retorna a soma deles. O Service foi configurado com as seguintes características:

| Elemento | Configuração |
|---|---|
| Nome do Node | `add_two_ints_server` |
| Tipo de Service | `example_interfaces/srv/AddTwoInts` |
| Nome do Service | `add_two_ints` |
| Request | `a` e `b` |
| Response | `sum` |
| Método de tratamento | `callback_add_two_ints()` |

O tipo do Service é importado de `example_interfaces.srv`, e não de `example_interfaces.msg`, como nos Topics. O `AddTwoInts` define a estrutura da comunicação: `AddTwoInts.Request`, com os campos `a` e `b`, e `AddTwoInts.Response`, com o campo `sum`.

![Import do tipo AddTwoInts](images/21-import-do-tipo-addtwoints.jpg)

A classe `AddTwoIntsServerNode` herda de `Node` e, no construtor, cria o Service com `create_service()`, que recebe três argumentos: o tipo do Service (`AddTwoInts`), o nome do Service (`add_two_ints`) e o callback (`callback_add_two_ints`), executado a cada requisição recebida. Em seguida, uma mensagem informa que o Service está pronto para receber requisições.

O callback recebe dois parâmetros, `request` e `response`. Ele soma `request.a` e `request.b`, armazena o resultado em `response.sum`, registra a operação no terminal e devolve `response`. O retorno é obrigatório, pois é ele que envia a resposta de volta ao Client.

![Implementação do AddTwoIntsServerNode](images/22-implementacao-do-service-server.jpg)

O executável `add_two_ints_server_executable` foi registrado no `setup.py`.

## 10. Implementação do Service Client sem OOP

Foi criado o Node `add_two_ints_client_no_oop`, responsável por enviar uma requisição ao Service `add_two_ints` e exibir o resultado. Nessa versão, não foi criada uma classe: o Node é instanciado diretamente na função `main()` com `Node("add_two_ints_client_no_oop")`, e toda a lógica ocorre de forma sequencial dentro dela.

O Client é criado com `create_client()`, que recebe o tipo e o nome do Service, os mesmos utilizados no Server. Em seguida, o laço `while not client.wait_for_service(1.0)` aguarda até 1 segundo pela disponibilidade do Service e, enquanto ele não estiver disponível, registra um aviso e tenta novamente. Isso evita o envio de uma requisição a um Server que ainda não foi iniciado.

![Criação do Client e espera pelo Service](images/23-criacao-do-client-e-espera-pelo-service.jpg)

Com o Service disponível, a requisição é montada: `AddTwoInts.Request()` cria o objeto da requisição, e os campos `a` e `b` recebem os valores `10` e `2`. O método `client.call_async(request)` envia a requisição sem bloquear a execução e retorna um `future`, que representa a resposta ainda pendente. Já `rclpy.spin_until_future_complete(node, future)` mantém o Node processando eventos até que a resposta chegue.

Quando o `future` é concluído, `future.result()` retorna a resposta, e o valor de `sum` é exibido no terminal. Por fim, `rclpy.shutdown()` encerra o Node.

![Requisição e resposta no Client sem OOP](images/24-requisicao-e-resposta-no-client-sem-oop.jpg)

Após o registro do executável `add_two_ints_client_no_oop_executable` no `setup.py`, o pacote foi recompilado. O Server e o Client foram executados em terminais separados:

```bash
ros2 run my_py_pkg add_two_ints_server_executable
ros2 run my_py_pkg add_two_ints_client_no_oop_executable
```

O Server registrou a requisição recebida e o Client exibiu o resultado `10 + 2 = 12`, retornando ao terminal em seguida.

![Execução do Server e do Client sem OOP](images/25-execucao-do-server-e-client-sem-oop.jpg)

## 11. Implementação do Service Client com OOP

Foi criado o Node `add_two_ints_client`, que realiza a mesma operação do Client anterior, agora organizado na classe `AddTwoIntsClient`, que herda de `Node`. Nessa versão, o Client pode enviar várias requisições em sequência sem bloquear a execução.

No construtor, `super().__init__("add_two_ints_client")` define o nome do Node, e `self.create_client(AddTwoInts, "add_two_ints")` cria o Client. Ele é armazenado no atributo `client_` para poder ser utilizado pelos demais métodos da classe.

![Construtor do Client com OOP](images/26-construtor-do-client-com-oop.jpg)

Foi importado o `partial`, da biblioteca padrão `functools`. Ele cria uma nova função com alguns argumentos já preenchidos, e foi necessário porque o callback que trata a resposta precisa conhecer a requisição que a originou, mas recebe automaticamente apenas o `future`.

![Import do functools.partial](images/27-import-do-functools-partial.jpg)

O método `call_add_two_ints_service(a, b)` concentra o envio da requisição. Ele aguarda a disponibilidade do Service, como na versão anterior, cria a `Request` com os valores recebidos em `a` e `b` e a envia com `call_async()`. Em vez de bloquear até a resposta chegar, o método registra um callback com `future.add_done_callback()`, executado automaticamente quando a resposta estiver pronta. O uso de `partial(self.callback_call_add_two_ints, request=request)` repassa a requisição enviada ao callback, junto com o `future`.

![Método call_add_two_ints_service](images/28-metodo-call-add-two-ints-service.jpg)

O callback `callback_call_add_two_ints()` recebe o `future` e a `request`. Ele obtém a resposta com `future.result()` e exibe no terminal o resultado da soma, utilizando `request.a` e `request.b` para mostrar quais valores foram somados e `response.sum` para o resultado.

![Callback do Client com OOP](images/29-callback-do-client-com-oop.jpg)

Na função `main()`, o Node é criado e `call_add_two_ints_service()` é chamado três vezes, com os valores `(10, 2)`, `(5, 3)` e `(6, 7)`. Como o envio é assíncrono, as três requisições são enviadas em sequência, sem esperar a resposta de cada uma. Depois disso, `rclpy.spin(node)` mantém o Node em execução para que os callbacks sejam chamados quando as respostas chegarem. É nesse cenário que o `partial` se mostra útil: cada callback sabe a qual requisição a sua resposta corresponde.

![Múltiplas requisições no main](images/30-multiplas-requisicoes-no-main.jpg)

O executável `add_two_ints_client_executable` foi registrado no `setup.py`, e o Server e o Client foram executados em terminais separados:

```bash
ros2 run my_py_pkg add_two_ints_server_executable
ros2 run my_py_pkg add_two_ints_client_executable
```

O Server recebeu e registrou as três requisições, e o Client exibiu os três resultados correspondentes: `10 + 2 = 12`, `5 + 3 = 8` e `6 + 7 = 13`.

![Execução do Server e do Client com OOP](images/31-execucao-do-server-e-client-com-oop.jpg)

As duas versões do Client diferem principalmente na forma de esperar a resposta:

| Aspecto | Client sem OOP | Client com OOP |
|---|---|---|
| Estrutura | Tudo na função `main()` | Classe `AddTwoIntsClient`, que herda de `Node` |
| Espera pela resposta | `rclpy.spin_until_future_complete()` aguarda a resposta antes de continuar | Callback registrado com `add_done_callback()`, chamado quando a resposta chega |
| Encerramento | O Node é encerrado após receber a resposta | O Node permanece em `rclpy.spin()` |
| Requisições no exemplo | Uma (`10 + 2`) | Três (`10 + 2`, `5 + 3` e `6 + 7`) |

## 12. Criação do pacote de interfaces personalizadas

Até aqui, os exemplos utilizaram tipos do pacote `example_interfaces`, voltado a testes e aprendizado. Em uma aplicação real, o ideal é criar interfaces próprias, com nomes e campos que representem o significado dos dados. Para isso, foi criado um pacote dedicado apenas a interfaces, o `my_robot_interfaces`, cujo nome segue a convenção de começar com o nome do robô e terminar com `_interfaces`. Manter as interfaces em um pacote separado também evita dependências cruzadas entre os pacotes que as utilizam.

```bash
cd /ros2_ws/src
ros2 pkg create my_robot_interfaces
```

Como o pacote não possui código-fonte, as pastas `include/` e `src/`, geradas por padrão, foram removidas. Foi criada a pasta `msg/`, para as Messages e, mais adiante, a pasta `srv/`, para os Services.

No `package.xml`, foram adicionadas três linhas:

| Linha | Função |
|---|---|
| `<buildtool_depend>rosidl_default_generators</buildtool_depend>` | Ferramenta de build que gera o código das interfaces (Python, C++ etc.) a partir das suas definições |
| `<exec_depend>rosidl_default_runtime</exec_depend>` | Dependência de execução necessária para utilizar as interfaces geradas |
| `<member_of_group>rosidl_interface_packages</member_of_group>` | Indica que o pacote pertence ao grupo de pacotes de interfaces |

![Configuração do package.xml do pacote de interfaces](images/32-package-xml-do-pacote-de-interfaces.jpg)

No `CMakeLists.txt`, também foram adicionados três elementos:

| Comando | Função |
|---|---|
| `find_package(rosidl_default_generators REQUIRED)` | Localiza o gerador de código das interfaces |
| `rosidl_generate_interfaces(${PROJECT_NAME} ...)` | Gera as interfaces listadas: o primeiro argumento é o nome do projeto e, em seguida, cada interface é escrita em uma linha, entre aspas e sem vírgulas |
| `ament_export_dependencies(rosidl_default_runtime)` | Exporta a dependência de execução para os pacotes que utilizarem as interfaces |

Os textos de exemplo dentro de `rosidl_generate_interfaces()` são apenas um modelo e foram substituídos pelos caminhos das interfaces criadas, como mostrado nas próximas seções.

![Configuração do CMakeLists.txt do pacote de interfaces](images/33-cmakelists-do-pacote-de-interfaces.jpg)

## 13. Criação e uso de uma Message personalizada

Foi criada a Message `HardwareStatus`, na pasta `msg/` do pacote, para representar o estado do hardware de um robô. Cada linha da definição declara um campo, escrito na forma `tipo nome`:

| Campo | Tipo | Descrição |
|---|---|---|
| `temperature` | `float64` | Temperatura |
| `are_motors_ready` | `bool` | Indica se os motores estão prontos |
| `debug_message` | `string` | Mensagem de depuração |

O nome do arquivo usa CamelCase e a extensão `.msg`, enquanto os nomes dos campos usam letras minúsculas separadas por `_`.

![Definição da Message HardwareStatus](images/34-definicao-da-message-hardwarestatus.jpg)

O arquivo não é compilado automaticamente, por isso foi adicionado à função `rosidl_generate_interfaces()` com o caminho relativo `msg/HardwareStatus.msg`. Por estar na pasta `msg/` e ter a extensão `.msg`, o ROS 2 identifica o arquivo como uma Message. Ao compilar o pacote, o sistema de build gera o código Python e C++ da interface, que pode então ser importado como qualquer outro tipo de mensagem.

![Registro da Message no CMakeLists.txt](images/35-registro-da-message-no-cmakelists.jpg)

Para utilizar a Message, foi criado no pacote `my_py_pkg` o Node `hardware_status_publisher`, responsável por publicar periodicamente o estado do hardware. Como o `my_py_pkg` passou a depender do novo pacote, `my_robot_interfaces` foi declarado com `<depend>` no `package.xml`, da mesma forma que `example_interfaces`, e o executável `hardware_status_publisher_executable` foi registrado no `setup.py`.

O import segue o mesmo padrão dos tipos de `example_interfaces`: `from my_robot_interfaces.msg import HardwareStatus`. Ele é formado pelo nome do pacote, por `msg` e pelo nome da interface.

![Import da Message HardwareStatus](images/36-import-da-message-no-node-python.jpg)

O Publisher foi configurado com as seguintes características:

| Elemento | Configuração |
|---|---|
| Nome do Node | `hardware_status_publisher` |
| Tipo de mensagem | `my_robot_interfaces/msg/HardwareStatus` |
| Topic | `hardware_status` |
| Profundidade da fila | `10` |
| Timer | `1 segundo` (1 Hz) |
| Método de publicação | `publish_hw_status()` |

A cada segundo, o método `publish_hw_status()` cria uma mensagem `HardwareStatus`, preenche os três campos (`temperature` com `25.0`, `are_motors_ready` com `True` e `debug_message` com `All systems operational`) e a publica no Topic `hardware_status`.

![Implementação do HardwareStatusPublisherNode](images/37-implementacao-do-hardware-status-publisher.jpg)

O Publisher foi executado e, em outro terminal, o Topic foi monitorado com `ros2 topic echo`:

```bash
ros2 run my_py_pkg hardware_status_publisher_executable
ros2 topic echo /hardware_status
```

O terminal do Publisher exibiu a mensagem de inicialização, e o `echo` passou a mostrar os três campos da Message a cada publicação, com as mensagens separadas por `---`.

![Execução do hardware_status_publisher e monitoramento do Topic](images/38-execucao-do-hardware-status-publisher.jpg)

## 14. Criação de um Service personalizado

A criação de um Service segue os mesmos passos da Message, mas o arquivo é criado na pasta `srv/` e usa a extensão `.srv`. Foi criado o Service `ComputeRectangleArea`, que recebe o comprimento e a largura de um retângulo e retorna a sua área. Como o Service representa uma ação ou cálculo, o nome começa com um verbo (`Compute`).

A definição é dividida em duas partes pelo separador `---`, que deve estar presente em todo arquivo `.srv`:

| Parte | Campo | Tipo |
|---|---|---|
| Request | `length` | `float64` |
| Request | `width` | `float64` |
| Response | `area` | `float64` |

![Definição do Service ComputeRectangleArea](images/39-definicao-do-service-computerectanglearea.jpg)

O arquivo foi adicionado à mesma função `rosidl_generate_interfaces()`, com o caminho `srv/ComputeRectangleArea.srv`, logo abaixo da Message e também sem vírgula entre as linhas.

![Registro do Service no CMakeLists.txt](images/40-registro-do-service-no-cmakelists.jpg)

Após recompilar o pacote, a definição do Service foi consultada com `ros2 interface show`:

```bash
ros2 interface show my_robot_interfaces/srv/ComputeRectangleArea
```

O comando recebe o nome da interface no formato `<pacote>/srv/<Nome>` (ou `msg`, no caso de Messages) e exibe os campos da Request, o separador `---` e os campos da Response. Isso confirma que o Service foi gerado e está disponível no ambiente.

![Consulta da definição do Service com ros2 interface show](images/41-introspeccao-do-service-com-ros2-interface-show.jpg)

## 15. Atividade Prática 04: interfaces customizadas com Topic e Service

Nesta atividade, foram criadas interfaces personalizadas para simular um painel de LEDs controlado pelo estado de uma bateria. O Node `led_panel` gerencia o estado de três LEDs e o publica em um Topic, enquanto o Node `battery` simula o ciclo de carga e, em cada etapa, solicita a alteração de um LED por meio de um Service.

A bateria inicia cheia, descarrega após 4 segundos e leva 6 segundos para recarregar completamente, repetindo o ciclo. O LED 3 do painel é o indicador da bateria: é ligado quando a bateria descarrega e desligado quando ela termina de recarregar. A atividade estabelece o seguinte fluxo:

```text
/set_led_client  →  /set_led  →  /led_panel  →  /led_panel_state
     Client         Service    Server/Publisher       Topic
```

### 15.1. Interfaces personalizadas

Foram criadas duas interfaces no pacote `my_robot_interfaces`: a Message `LedPanelState`, que representa o estado do painel, e o Service `SetLed`, utilizado para ligar ou desligar um LED.

A Message `LedPanelState` possui um único campo, `int64[] led_states`. O sufixo `[]` indica um array de tamanho variável, que em Python é representado por uma lista. Cada posição guarda o estado de um LED, sendo `0` para desligado e `1` para ligado.

![Definição da Message LedPanelState](images/42-definicao-da-message-ledpanelstate.jpg)

O Service `SetLed` foi definido da seguinte forma:

| Parte | Campo | Tipo | Descrição |
|---|---|---|---|
| Request | `led_number` | `int64` | Número do LED a ser alterado |
| Request | `state` | `int64` | Novo estado do LED |
| Response | `success` | `bool` | Indica se a operação foi realizada |

![Definição do Service SetLed](images/43-definicao-do-service-setled.jpg)

As duas interfaces foram adicionadas à função `rosidl_generate_interfaces()` do `CMakeLists.txt`, abaixo das interfaces anteriores.

![Registro das interfaces no CMakeLists.txt](images/44-registro-das-interfaces-no-cmakelists.jpg)

### 15.2. Node `led_panel`

Foi criado o Node `led_panel`, que combina um Publisher e um Service Server:

| Elemento | Configuração |
|---|---|
| Nome do Node | `led_panel` |
| Estado inicial | `[0, 0, 0]` (três LEDs desligados) |
| Publisher | `LedPanelState` no Topic `led_panel_state`, com fila `10` |
| Timer | `1 segundo`, chamando `publish_led_states()` |
| Service Server | `SetLed` com o nome `set_led`, tratado por `callback_set_led()` |

O estado dos LEDs é mantido na lista `led_states_`. A cada segundo, o método `publish_led_states()` copia essa lista para o campo `led_states` de uma mensagem `LedPanelState` e a publica.

O callback `callback_set_led()` trata as requisições do Service. Como o LED 3 é o indicador da bateria, a requisição só é aceita se `led_number` for `3` e `state` for `0` ou `1`. Quando isso não acontece, a resposta é `success = False` e o estado dos LEDs não é alterado. Quando a requisição é válida, a posição `led_number - 1` da lista recebe o valor de `state`, já que os LEDs são numerados a partir de `1` e a lista começa no índice `0`, e a resposta é `success = True`. Nos dois casos, o callback devolve `response`.

![Implementação do LEDPanelNode](images/45-implementacao-do-led-panel.jpg)

### 15.3. Node `battery`

Foi criado o Node `battery`, implementado no arquivo `battery.py` e registrado no ROS 2 com o nome `set_led_client`. Ele é um Service Client do `set_led` e simula o ciclo da bateria:

| Elemento | Configuração |
|---|---|
| Nome do Node | `set_led_client` |
| Service Client | `SetLed` com o nome `set_led` |
| Nível da bateria | `battery_level_`, com os valores `"full"` (cheia) e `"empty"` (vazia) |
| Estado inicial | `"full"` |
| Timer | `4 segundos` com a bateria cheia e `6 segundos` com a bateria vazia |

O envio da requisição segue o mesmo padrão do Client com OOP da seção 11: o método `call_set_led_service(led_number, state)` monta a Request e a envia com `call_async()`, e o callback `callback_call_set_led()`, associado com `partial`, exibe o resultado no terminal.

![Início do Node battery](images/46-inicio-do-node-battery.jpg)

A lógica do ciclo está no método `publish_set_led()`, chamado pelo Timer. Com a bateria cheia (`"full"`), ele envia uma requisição para ligar o LED 3, indicador da bateria, destrói o Timer atual, cria um novo de 6 segundos, referente à recarga, e muda o nível para `"empty"`. Com a bateria vazia, envia uma requisição para desligar o LED 3, destrói o Timer, cria um novo de 4 segundos e volta o nível para `"full"`.

Para alternar entre os intervalos de 4 e 6 segundos, o Timer atual é destruído com `destroy_timer()` e um novo é criado com o novo período.

![Lógica do ciclo da bateria e função main](images/47-logica-da-bateria-e-main.jpg)

### 15.4. Compilação e execução

Como o `my_py_pkg` depende do `my_robot_interfaces`, o pacote de interfaces foi compilado primeiro e, em seguida, o `my_py_pkg`, com os executáveis `led_panel_executable` e `battery_executable` registrados no `setup.py`.

```bash
colcon build --packages-select my_robot_interfaces
colcon build --packages-select my_py_pkg
```

![Compilação dos pacotes my_robot_interfaces e my_py_pkg](images/48-compilacao-dos-dois-pacotes.jpg)

Os dois Nodes foram executados em terminais separados e, em um terceiro terminal, o Topic `led_panel_state` foi monitorado:

```bash
ros2 run my_py_pkg led_panel_executable
ros2 run my_py_pkg battery_executable
ros2 topic echo /led_panel_state
```

O `led_panel` exibiu a mensagem de inicialização, e o `battery` registrou o resultado de cada requisição. Pelos timestamps registrados, o LED 3 foi ligado (`state 1`), desligado 6 segundos depois (`state 0`) e ligado novamente 4 segundos depois (`state 1`), todas as vezes com `success` igual a `True`. No `echo`, a lista `led_states` passou de `0, 0, 0` para `0, 0, 1` quando o LED 3 foi ligado, confirmando que o Service alterou o estado publicado pelo Topic.

![Execução dos Nodes led_panel e battery e monitoramento de led_panel_state](images/49-execucao-do-led-panel-e-da-battery.jpg)

## 16. Declaração e uso de Parâmetros em um Node Python

Até aqui, valores como o número publicado e o período do Timer estavam fixos no código, e qualquer mudança exigia editar o arquivo e recompilar o pacote. Os Parâmetros resolvem isso: são valores de configuração pertencentes a um Node, definidos no momento em que ele é iniciado, sem modificar o código.

Para experimentar esse recurso, o Node `number_publisher`, criado na Atividade Prática 02, foi alterado para declarar dois Parâmetros no construtor com `declare_parameter()`, que recebe o nome do Parâmetro e seu valor padrão:

| Parâmetro | Tipo | Valor padrão | Uso |
|---|---|---|---|
| `number` | inteiro | `2` | Valor publicado no Topic `number` |
| `timer_period` | real | `1.0` | Período do Timer, em segundos |

O tipo de cada Parâmetro é definido pelo valor padrão: como `timer_period` foi declarado com `1.0`, ele é um número real, e não inteiro.

O Timer passou a ser criado com `self.get_parameter("timer_period").value`, e o método `publish_number()` passou a preencher `msg.data` com `self.get_parameter("number").value`. O `.value` é necessário porque `get_parameter()` retorna um objeto `Parameter`, e não o valor diretamente.

![Declaração dos Parâmetros no number_publisher](images/50-declaracao-de-parametros.jpg)

Executado sem argumentos, o Node utiliza os valores padrão e publica `2` a cada segundo. O traceback exibido no terminal é apenas o encerramento do Node com `Ctrl+C` (`KeyboardInterrupt`), e não um erro.

![Execução com os valores padrão dos Parâmetros](images/51-execucao-com-valores-padrao.jpg)

Os valores podem ser definidos na linha de comando com `-p`, após `--ros-args`, no formato `nome:=valor`:

```bash
ros2 run my_py_pkg number_publisher_executable --ros-args -p number:=12 -p timer_period:=0.5
```

Com isso, o mesmo executável passou a publicar `12` a cada 0,5 segundo, sem nenhuma alteração no código.

![Execução com Parâmetros definidos na linha de comando](images/52-execucao-com-parametros-na-linha-de-comando.jpg)

## 17. Arquivos YAML de Parâmetros

Quando há muitos Parâmetros, passá-los um a um com `-p` se torna pouco prático. A alternativa é reuni-los em um arquivo YAML. Para isso, foi criada a pasta `yaml_params` dentro de `src`:

```bash
cd /ros2_ws/src
mkdir yaml_params
cd yaml_params/
```

![Criação da pasta yaml_params](images/53-criacao-da-pasta-yaml-params.jpg)

Nela, foi criado o arquivo `number_params.yaml`, com a seguinte estrutura:

| Nível | Conteúdo | Função |
|---|---|---|
| 1 | `/number_publisher:` | Nome do Node ao qual os Parâmetros pertencem |
| 2 | `ros__parameters:` | Palavra-chave fixa, escrita com dois `_` |
| 3 | `number: 12` e `timer_period: 0.5` | Parâmetros e seus valores |

Como no YAML a hierarquia é definida pela indentação, cada nível fica deslocado em relação ao anterior.

![Arquivo number_params.yaml](images/54-arquivo-yaml-de-parametros.jpg)

O arquivo é carregado com `--params-file`, seguido do seu caminho:

```bash
ros2 run my_py_pkg number_publisher_executable --ros-args --params-file /ros2_ws/src/yaml_params/number_params.yaml
```

O `echo` passou a mostrar o valor `12`, e o `ros2 topic hz /number` mediu uma taxa média de `2.000` publicações por segundo, com intervalos de `0.500s`, confirmando que o `timer_period` de `0.5` foi aplicado.

![Execução com o arquivo YAML e medição da frequência com ros2 topic hz](images/55-execucao-com-arquivo-yaml-e-topic-hz.jpg)

Um mesmo arquivo YAML pode conter Parâmetros de vários Nodes. O arquivo foi alterado para conter duas seções, uma para cada instância:

| Node | `number` | `timer_period` |
|---|---|---|
| `number_publisher1` | `12` | `0.5` |
| `number_publisher2` | `67` | `1.0` |

![Arquivo YAML com Parâmetros para dois Nodes](images/56-yaml-com-dois-nodes.jpg)

As duas instâncias foram iniciadas com o mesmo arquivo, usando o remapeamento `__node` visto na seção 7 para que cada uma tivesse o nome correspondente a uma seção do YAML:

```bash
ros2 run my_py_pkg number_publisher_executable --ros-args -r __node:=number_publisher1 --params-file /ros2_ws/src/yaml_params/number_params.yaml
ros2 run my_py_pkg number_publisher_executable --ros-args -r __node:=number_publisher2 --params-file /ros2_ws/src/yaml_params/number_params.yaml
```

Como os dois Nodes publicam no mesmo Topic `number`, o `echo` mostrou os valores `12` e `67` intercalados. O `12` aparece duas vezes para cada `67`, já que o `number_publisher1` publica a cada 0,5 segundo e o `number_publisher2`, a cada 1 segundo.

![Execução de dois Nodes com o mesmo arquivo YAML](images/57-execucao-de-dois-nodes-com-yaml.jpg)

## 18. Callback de alteração de Parâmetros

Até aqui, os Parâmetros eram lidos apenas no momento em que o Node é iniciado. Para que o Node também reaja a alterações feitas com ele em execução, foi registrado um callback de Parâmetros.

Para a tipagem do callback, foi importada a classe `Parameter`:

```python
from rclpy.parameter import Parameter
```

![Import da classe Parameter](images/58-import-de-parameter.jpg)

No construtor, logo após a declaração dos Parâmetros, o método `parameters_callback()` foi registrado com `add_post_set_parameters_callback()`. Esse callback é chamado depois que um ou mais Parâmetros são alterados com sucesso.

![Registro do callback de Parâmetros](images/59-registro-do-callback-de-parametros.jpg)

O callback recebe a lista de Parâmetros alterados e percorre cada um deles:

| Parâmetro | Ação |
|---|---|
| `number` | Armazena o novo valor em `self.number_` e registra a alteração no terminal |
| `timer_period` | Cancela o Timer atual com `cancel()`, cria um novo com o período atualizado e registra a alteração no terminal |

Ao final, o callback registra a mensagem `Parameter values updated.`.

![Implementação do parameters_callback](images/60-implementacao-do-callback-de-parametros.jpg)

## 19. Alteração de Parâmetros em tempo de execução

Com o callback registrado e o pacote recompilado, os Parâmetros foram alterados com o Node já em execução, por meio do comando `ros2 param set`, que recebe o nome do Node, o nome do Parâmetro e o novo valor.

O `number_publisher` foi iniciado com os valores padrão e, enquanto publicava `2`, o Parâmetro `number` foi alterado em outro terminal:

![number_publisher publicando o valor padrão](images/61-antes-do-ros2-param-set.jpg)

```bash
ros2 param set /number_publisher number 9
```

O comando retornou `Set parameter successful`, e o `echo` passou de `2` para `9`. A mudança tem efeito imediato porque `publish_number()` consulta o Parâmetro com `get_parameter()` a cada publicação. No terminal do Node, o callback registrou as mensagens `Parameter 'number' updated to 9.` e `Parameter values updated.`, confirmando que foi chamado logo após a alteração.

![Alteração do Parâmetro number com ros2 param set](images/62-execucao-do-ros2-param-set.jpg)

## 20. Criação do pacote de bringup

Até aqui, cada Node era iniciado em um terminal próprio com `ros2 run`. Em uma aplicação com vários Nodes isso se torna trabalhoso, e os Launch Files resolvem esse problema: são arquivos que iniciam e configuram vários Nodes com um único comando.

Os Launch Files ficam em um pacote próprio, o pacote de bringup, cujo nome segue a convenção `<nome do robô>_bringup`. Assim como o pacote de interfaces (seção 12), ele tem uma única responsabilidade, que é iniciar a aplicação, e por isso não contém código dos Nodes. Foi criado o pacote `my_robot_bringup`:

```bash
cd /ros2_ws/src
ros2 pkg create my_robot_bringup
```

![Criação do pacote my_robot_bringup](images/63-criacao-do-pacote-de-bringup.jpg)

Como o pacote não possui código-fonte, as pastas `include/` e `src/`, geradas por padrão, foram removidas, e foi criada a pasta `launch/`, onde ficarão os Launch Files:

```bash
cd my_robot_bringup
rm -r include/ src/
mkdir launch
```

![Remoção das pastas include e src](images/64-remocao-de-include-e-src.jpg)

![Criação da pasta launch](images/65-criacao-da-pasta-launch.jpg)

No `CMakeLists.txt`, a pasta `launch` foi instalada com o comando `install(DIRECTORY ...)`, que copia a pasta para o diretório `share` do pacote. Isso é necessário porque o `ros2 launch` procura os arquivos no pacote instalado, e não na pasta `src`.

```cmake
install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
)
```

![Instalação da pasta launch no CMakeLists.txt](images/66-instalacao-da-pasta-launch-no-cmakelists.jpg)

No `package.xml`, foram declaradas dependências de execução (`<exec_depend>`) dos pacotes cujos Nodes poderão ser iniciados pelos Launch Files, `my_py_pkg` e `my_cpp_pkg`. Elas são de execução, e não de compilação, porque o pacote de bringup só precisa que esses pacotes estejam instalados quando a aplicação for iniciada.

![Dependências de execução no package.xml](images/67-dependencias-de-execucao-no-package-xml.jpg)

## 21. Launch File em XML

Foi criado o arquivo `number_app.launch.xml` na pasta `launch/`, com o nome seguindo o padrão `<nome>.launch.xml`. Ele inicia os dois Nodes da Atividade Prática 02, o `number_publisher` e o `number_counter`.

```xml
<launch>
    <node pkg="my_py_pkg" exec="number_publisher_executable" />
    <node pkg="my_py_pkg" exec="number_counter_executable" />
</launch>
```

Todo Launch File em XML tem a tag `<launch>` como raiz, e cada Node é uma tag `<node>` com dois atributos: `pkg`, com o nome do pacote, e `exec`, com o nome do executável registrado no `setup.py`, o mesmo utilizado no `ros2 run`.

![Launch File number_app.launch.xml](images/68-launch-file-xml.jpg)

Como o arquivo é copiado para a pasta `install`, o pacote precisa ser recompilado a cada alteração nos Launch Files. Em seguida, a aplicação foi iniciada com `ros2 launch`, que recebe o nome do pacote e o nome do arquivo:

```bash
colcon build --packages-select my_robot_bringup
ros2 launch my_robot_bringup number_app.launch.xml
```

O `ros2 launch` informou o PID de cada processo, e as mensagens de inicialização do `number_publisher` e do `number_counter` apareceram no mesmo terminal, sem a necessidade de abrir um terminal para cada Node.

![Execução do Launch File em XML](images/69-execucao-do-launch-file-xml.jpg)

## 22. Launch File em Python e inclusão em XML

O mesmo Launch File também pode ser escrito em Python, no arquivo `number_app.launch.py`. Nesse formato, o arquivo precisa conter a função `generate_launch_description()`, que cria um `LaunchDescription`, adiciona os Nodes a ele com `add_action()` e o retorna.

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    ld = LaunchDescription()

    number_publisher = Node(
        package='my_py_pkg',
        executable='number_publisher_executable'
    )

    number_counter = Node(
        package='my_py_pkg',
        executable='number_counter_executable'
    )

    ld.add_action(number_publisher)
    ld.add_action(number_counter)

    return ld
```

Os atributos `pkg` e `exec` do XML correspondem a `package` e `executable` no Python. O XML é mais enxuto e declarativo, enquanto o Python permite usar a linguagem completa, com variáveis, cálculo de caminhos e lógica.

![Launch File number_app.launch.py](images/70-launch-file-python.jpg)

Após recompilar o pacote, o Launch File foi executado da mesma forma, trocando apenas a extensão:

```bash
ros2 launch my_robot_bringup number_app.launch.py
```

![Execução do Launch File em Python](images/71-execucao-do-launch-file-python.jpg)

Um Launch File também pode incluir outro, inclusive de formato diferente. O arquivo `number_app_from_python.launch.xml` inclui o Launch File em Python com a tag `<include>`. O trecho `$(find-pkg-share my_robot_bringup)` é substituído pelo caminho da pasta `share` do pacote instalado, o que evita escrever caminhos absolutos.

```xml
<launch>
    <include file="$(find-pkg-share my_robot_bringup)/launch/number_app.launch.py" />
</launch>
```

![Launch File XML que inclui o Launch File em Python](images/72-include-do-launch-file-python-no-xml.jpg)

Ao executar `ros2 launch my_robot_bringup number_app_from_python.launch.xml`, os dois Nodes foram iniciados normalmente.

![Execução do Launch File que inclui o Launch File em Python](images/73-execucao-do-include.jpg)

## 23. Nomes e remapeamentos no Launch File

Na seção 7, o nome do Node e os Topics foram alterados na linha de comando, com `-r __node:=...` e `-r robot_news:=...`. Nos Launch Files, o mesmo é feito de forma permanente, sem digitar os argumentos a cada execução:

| Função | XML | Python |
|---|---|---|
| Nome do Node | atributo `name` | argumento `name` |
| Remapeamento | tag `<remap from="..." to="..."/>` dentro de `<node>` | argumento `remappings=[('from', 'to')]` |

Primeiro, os Nodes receberam os nomes `my_number_publisher` e `my_number_counter`:

![Atributo name nos Nodes do Launch File XML](images/74-nomes-dos-nodes-no-launch-file-xml.jpg)

Em seguida, o Topic `/number` foi remapeado para `/my_number`. O remapeamento foi aplicado nos dois Nodes, pois o `number_publisher` publica nesse Topic e o `number_counter` se inscreve nele. Se apenas um dos lados fosse remapeado, os Nodes deixariam de se comunicar.

![Remapeamento do Topic number no Launch File XML](images/75-remapeamento-no-launch-file-xml.jpg)

Com a aplicação em execução, o `ros2 topic list` mostrou `/my_number` no lugar de `/number`, além de `/number_count`, que não foi remapeado.

![Lista de Topics após o remapeamento](images/76-topics-apos-o-remapeamento.jpg)

A versão em Python utiliza `name` e `remappings`:

```python
number_publisher = Node(
    package='my_py_pkg',
    executable='number_publisher_executable',
    name='my_number_publisher',
    remappings=[('/number', '/my_number')]
)
```

![Nomes e remapeamentos no Launch File Python](images/77-nomes-e-remapeamentos-no-launch-file-python.jpg)

## 24. Parâmetros no Launch File

Os Parâmetros da seção 16 também podem ser definidos no Launch File. A forma mais direta é escrevê-los dentro do próprio Node, com a tag `<param name="..." value="..."/>` no XML ou com uma lista de dicionários em `parameters` no Python. Foram usados os mesmos valores padrão do `number_publisher`, `2` e `1.0`.

![Parâmetros dentro do Launch File XML](images/78-parametros-no-launch-file-xml.jpg)

```python
parameters=[
    {'number': 2},
    {'timer_period': 1.0}
]
```

![Parâmetros dentro do Launch File Python](images/79-parametros-no-launch-file-python.jpg)

Com essa configuração, o `ros2 topic echo my_number` continuou mostrando o valor `2`. Como os valores são iguais aos padrões do Node, o resultado não muda, mas agora quem define esses valores é o Launch File.

![Execução com os Parâmetros definidos no Launch File](images/80-execucao-com-parametros-do-launch-file.jpg)

Com muitos Parâmetros, é melhor usar um arquivo YAML, como na seção 17. Foi criada a pasta `config/` no pacote de bringup, e a pasta foi adicionada ao `install(DIRECTORY ...)` do `CMakeLists.txt`, ao lado de `launch`, para que seja instalada junto com ela.

```cmake
install(DIRECTORY
  launch config
  DESTINATION share/${PROJECT_NAME}/
)
```

![Instalação da pasta config no CMakeLists.txt](images/81-instalacao-da-pasta-config-no-cmakelists.jpg)

O arquivo `number_app.yaml` segue a mesma estrutura da seção 17. A chave de nível 1 é o nome do Node, que agora é o nome definido no Launch File (`my_number_publisher`).

```yaml
/my_number_publisher:
  ros__parameters:
    number: 2
    timer_period: 1.0
```

![Arquivo number_app.yaml](images/82-arquivo-yaml-de-parametros-do-launch-file.jpg)

No XML, o arquivo foi carregado com `<param from="..."/>`, e as tags com valores fixos foram comentadas:

```xml
<param from="$(find-pkg-share my_robot_bringup)/config/number_app.yaml"/>
```

![Arquivo YAML carregado no Launch File XML](images/83-yaml-no-launch-file-xml.jpg)

No Python, o caminho do arquivo é montado com `get_package_share_directory()`, da biblioteca `ament_index_python`, que equivale ao `find-pkg-share` do XML, e com `os.path.join()`. O resultado é passado em `parameters=[param_config]`.

```python
from ament_index_python.packages import get_package_share_directory
import os

param_config = os.path.join(get_package_share_directory('my_robot_bringup'),
                            'config', 'number_app.yaml')
```

![Arquivo YAML carregado no Launch File Python](images/84-yaml-no-launch-file-python.jpg)

## 25. Namespaces

Um namespace é um prefixo adicionado ao nome do Node e aos nomes relativos que ele cria, como os de Topics e Services. O nome completo do Node passa a ser `<namespace>/<nome>`.

Na linha de comando, o namespace é definido com o remapeamento `__ns`. Ao executar o `number_publisher` com `-r __ns:=/test`, o `ros2 node list` mostrou o Node como `/test/number_publisher`, e o nome do logger também passou a incluir o namespace (`test.number_publisher`).

```bash
ros2 run my_py_pkg number_publisher_executable --ros-args -r __ns:=/test
ros2 node list
```

![Node executado com namespace na linha de comando](images/85-namespace-na-linha-de-comando.jpg)

No Launch File, o namespace é definido pelo atributo `namespace` no XML ou pelo argumento `namespace` no Python. Foi usado o namespace `/abc` nos dois Nodes:

```xml
<node pkg="my_py_pkg" exec="number_publisher_executable" name="my_number_publisher" namespace="/abc">
    <remap from="number" to="my_number"/>
    ...
</node>
```

![Namespace no Launch File XML](images/86-namespace-no-launch-file-xml.jpg)

```python
number_publisher = Node(
    package='my_py_pkg',
    executable='number_publisher_executable',
    namespace='/abc',
    name='my_number_publisher',
    remappings=[('number', 'my_number')],
    parameters=[param_config]
)
```

![Namespace no Launch File Python](images/87-namespace-no-launch-file-python.jpg)

**Atenção à barra `/`.** Nos remapeamentos da seção 23, os nomes eram escritos com barra (`/number` e `/my_number`). Em ROS 2, um nome que começa com `/` é absoluto, e por isso o namespace não é atribuído a ele. Ao adicionar `/` antes do nome no código, o namespace é bloqueado. Para que o namespace seja aplicado, os remapeamentos foram reescritos como nomes relativos, `number` e `my_number`, sem a barra, e o Topic passa a ser `/abc/my_number`.

### 25.1. Por que usar Namespaces em vez de renomear Nodes?

Como foi visto na seção 7, também é possível renomear um Node na execução com `__node`, e remapear seus Topics um a um. Isso funciona, mas os Namespaces resolvem problemas que o simples renomear não resolve:

| Aspecto | Renomear (`__node` / `name`) | Namespace (`__ns` / `namespace`) |
|---|---|---|
| O que é alterado | Apenas o nome do próprio Node | O nome do Node e todos os nomes relativos que ele cria (Topics, Services) |
| Separar duas instâncias do mesmo robô | Exige inventar um nome único para cada Node e remapear cada Topic manualmente | Basta um prefixo por robô, sem alterar os nomes originais |
| Nomes resultantes | Nomes planos, como `camera_robo1` e `camera_robo2`, em que a organização depende de uma convenção seguida à mão | Nomes hierárquicos, como `/robo1/camera` e `/robo2/camera`, em que o mesmo nome de Node pode se repetir em namespaces diferentes |
| Reaproveitamento | A cada novo robô é preciso editar nomes e remapeamentos | O mesmo Launch File e o mesmo código servem para todos os robôs, mudando só o namespace |

Em resumo, o nome diz o que o Node faz, enquanto o namespace diz a qual grupo ou robô ele pertence. Em uma aplicação com muitos Nodes e Topics, mudar um único prefixo é mais simples e menos sujeito a erros do que renomear e remapear cada elemento. As duas técnicas se complementam: um Node pode ter um nome próprio e estar dentro de um namespace.

## 26. Atividade Prática 06: orquestração multi-nó com Launch Files

Nesta atividade, o Node `robot_news_station` da seção 3 passou a receber o nome do robô por Parâmetro, e Launch Files foram criados para iniciar, com um único comando, cinco estações com nomes de robôs diferentes e um `smartphone` que recebe as notícias de todas elas. O fluxo é o seguinte:

```text
robot_news_station_Giskard ──┐
robot_news_station_Daneel  ──┤
robot_news_station_R2D2    ──┼──  /robot_news  ──  /smartphone
robot_news_station_C3PO    ──┤
robot_news_station_BB8     ──┘
```

### 26.1. Parâmetros no Node `robot_news_station`

O Node foi alterado para declarar dois Parâmetros, utilizando o que foi visto nas seções 16 e 18:

| Parâmetro | Tipo | Valor padrão | Uso |
|---|---|---|---|
| `name` | string | `"R2-D2"` | Nome do robô utilizado nas mensagens |
| `timer_period` | real | `0.5` | Período do Timer, em segundos |

![Import da classe Parameter no robot_news_station](images/88-import-de-parameter-no-robot-news-station.jpg)

O valor de `name` é guardado em `self.robot_name`, e o Timer passou a ser criado com o valor de `timer_period`. O callback de Parâmetros foi registrado logo após a declaração dos Parâmetros.

![Declaração dos Parâmetros no robot_news_station](images/89-declaracao-dos-parametros-no-robot-news-station.jpg)

O método `publish_news()` passou a montar a mensagem com o nome do robô: `"Hi, this is " + self.robot_name + " bringing you the latest news!"`.

![Timer, registro do callback e publish_news](images/90-timer-e-registro-do-callback-no-robot-news-station.jpg)

O `parameters_callback()` trata as alterações dos dois Parâmetros: quando `name` muda, atualiza `self.robot_name`, e quando `timer_period` muda, cancela o Timer atual e cria outro com o novo período.

![parameters_callback do robot_news_station](images/91-callback-de-parametros-no-robot-news-station.jpg)

### 26.2. Arquivo YAML de Parâmetros

No arquivo `radio_config.yaml`, na pasta `config/`, foi criada uma seção para cada estação. A chave de cada seção é o nome do Node definido nos Launch Files, e o Parâmetro `name` recebe o nome do robô:

| Node | `name` |
|---|---|
| `robot_news_station_Giskard` | `"Giskard"` |
| `robot_news_station_Daneel` | `"Daneel"` |
| `robot_news_station_R2D2` | `"R2D2"` |
| `robot_news_station_C3PO` | `"C-3PO"` |
| `robot_news_station_BB8` | `"BB-8"` |

Todos os Nodes carregam o mesmo arquivo, mas cada um utiliza somente a seção que corresponde ao seu nome.

![Arquivo radio_config.yaml](images/92-arquivo-radio-config-yaml.jpg)

### 26.3. Launch File em XML

O arquivo `radio.launch.xml` contém cinco tags `<node>` com o mesmo executável, `robot_news_station_executable`, e nomes diferentes, cada uma carregando o `radio_config.yaml` com `<param from="..."/>`. A última tag inicia o `smartphone_executable`, sem nome definido e sem Parâmetros.

![Launch File radio.launch.xml](images/93-launch-file-radio-xml.jpg)

Após compilar o pacote `my_robot_bringup`, o Launch File foi executado:

```bash
colcon build --packages-select my_robot_bringup
ros2 launch my_robot_bringup radio.launch.xml
```

![Compilação do pacote my_robot_bringup](images/94-compilacao-do-pacote-de-bringup.jpg)

O `ros2 launch` iniciou seis processos, cinco estações e o `smartphone`, e cada estação registrou a mensagem de inicialização com o seu nome, como `robot_news_station_BB8` e `robot_news_station_Giskard`. O `smartphone` também iniciou e passou a registrar as notícias recebidas.

![Execução do radio.launch.xml](images/95-execucao-do-radio-launch-xml.jpg)

O `rqt_graph` confirmou a topologia esperada: as cinco estações publicam no Topic `/robot_news`, e o `/smartphone` se inscreve nele.

![rqt_graph com as cinco estações e o smartphone](images/96-rqt-graph-do-radio-launch-xml.jpg)

### 26.4. Launch File em Python

O mesmo Launch File foi escrito em Python, no arquivo `radio.launch.py`. O caminho do YAML é montado uma única vez em `param_config`, com `os.path.join()` e `get_package_share_directory()`, e reaproveitado por todos os Nodes com `parameters=[param_config]`. Cada estação é um `Node` com o mesmo `executable` e um `name` diferente, e todos são adicionados ao `LaunchDescription` com `add_action()`.

![Início do radio.launch.py](images/97-inicio-do-radio-launch-py.jpg)

![Final do radio.launch.py](images/98-final-do-radio-launch-py.jpg)

```bash
ros2 launch my_robot_bringup radio.launch.py
```

![Execução do radio.launch.py](images/99-execucao-do-radio-launch-py.jpg)

O `rqt_graph` apresentou o mesmo grafo do Launch File em XML, com as cinco estações, o Topic `/robot_news` e o `/smartphone`.

![rqt_graph do radio.launch.py](images/100-rqt-graph-do-radio-launch-py.jpg)

### 26.5. Inclusão do Launch File Python em um Launch File XML

Por fim, como na seção 22, foi criado o `radio_from_python.launch.xml`, que inclui o `radio.launch.py` com `<include>`:

```xml
<launch>
    <include file="$(find-pkg-share my_robot_bringup)/launch/radio.launch.py" />
</launch>
```

![Launch File XML que inclui o radio.launch.py](images/101-include-do-radio-launch-py-no-xml.jpg)

## Atualização do registro

Este README será atualizado até o fim do curso de ROS 2, incorporando os próximos conteúdos estudados, atividades práticas e registros do desenvolvimento.
