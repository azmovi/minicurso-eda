---
marp: true
description: Slides para o minicurso
author: Antonio Cicero
style: |
  .img-center {
    display: block;
    margin-left: auto;
    margin-right: auto;
    width: 50%;
  }
---

![bg left:40% 80%](./assets/faststream_logo.svg)

# Introdução à Arquitetura Orientada a Eventos com FastStream

<!--
_footer: Antonio Cicero Azevedo
-->

---

# Quem sou eu

- Antonio Cicero
- Piauiense
- Ciência da Computação - UFSCar
- Desenvolvedor de software - Vittude
  ![bg right:50% 90%](./assets/eu.jpg)

---

# Sumário

1. O que é arquitetura de software
2. O básico de Event-Driven Architecture
3. Nosso restaurante: um exemplo lúdico
4. Teste de carga: EDA vs request/response
5. Message brokers, AMQP e RabbitMQ
6. Mão na massa com FastStream

---

# O que é arquitetura de software

> Onde vivem? Do que se alimentam?

---

# O que é arquitetura de software

- "Architecture is about the important stuff. Whatever that is." — Ralph Johnson

  > Arquitetura é sobre as coisas importantes. Quaisquer que elas sejam

- "expert developers's shared understanding of the system design"
  > entendimento compartilhado do design do sistema pelos desenvolvedores experientes

---

# Principais Exemplos

### Arquitetura Hexagonal (Ports & Adapters)

<img src="./assets/ports-adpaters.png" alt="Ports & Adapters" class="img-center">

---

# Principais Exemplos

### Arquitetura Monolítica

![Diagrama Request-Based w:1000](./assets/monolito.svg)

---

# Principais Exemplos

### Arquitetura de Microsserviços

![Diagrama Arquitetura de Microsserviços w:800](./assets/microservice.svg)

---

# Principais Exemplos

### Arquitetura Model View Controller (MVC)

![Diagrama Request-Based w:1000](./assets/mvc.svg)

---

# Característica: Reativa a Eventos

- Sistema **reage** quando algo acontece, não espera requisições

> Ex: Email de recuperação de senha.

---

# Característica: Assíncrona

- Usuário envia evento e **não espera** resposta
- Processamento acontece quando der

> conversar no telefone vs mandar mensagem no WhatsApp

---

# Request-Based vs Event-Based

---

# Request-Based

![Diagrama Request-Based](./assets/request-based.svg)

---

# Arquitetura orientada a eventos (EDA)

![Diagrama eda](./assets/eda.svg)

---

# Event-Based

![Diagrama event-Based](./assets/event-based.svg)

---

# Características: Desacoplamento

- Produtores **não conhecem** consumidores
- Comunicação via **message broker** (intermediário)

---

# Características: Desacoplamento

![Diagrama desacoplado](./assets/desacoplado.svg)

---

# Vamos para um exemplo lúdico

---

# Vamos para um exemplo lúdico

- **Somos donos de um restaurante**

---

# Vamos para um exemplo lúdico

- Somos donos de um restaurante
- **Temos três esteiras**
  - comida
  - bebidas
  - sobremesas

---

# Vamos para um exemplo lúdico

- Somos donos de um restaurante
- Temos três esteiras
  - comida
  - bebidas
  - sobremesas
- **Temos um garçom que vai atender as mesas**

---

# Vamos para um exemplo lúdico

![Diagrama restaurante](./assets/restaurante.svg)

---

# Vamos analisar um teste prático com isso

- Nesse repositório eu tenho duas implementações
  - Request Based
  - Event Based

- Link para o repositório
  - https://github.com/azmovi/minicurso-eda

---

# Vamos analisar um teste prático com isso

- Biblioteca para fazer testes de carga
- [Locust](https://locust.io/)

---

# Vamos entender como o "garçom" funciona

---

# O que é um Message Broker

- É o **intermediário** que recebe, guarda e entrega mensagens
- No nosso exemplo, é o **garçom**
- Produtores entregam pedidos a ele e **não precisam saber** quem vai processar
- Garante que nenhuma mensagem se perca pelo caminho

---

# Os principais brokers

| Broker    | Prós                          | Contras                           |
| --------- | ----------------------------- | --------------------------------- |
| **Redis** | Simples de usar, multifunções | Mensageria não é o foco principal |

---

# Os principais brokers

| Broker    | Prós                                     | Contras                                        |
| --------- | ---------------------------------------- | ---------------------------------------------- |
| **Redis** | Simples de usar, multifunções            | Mensageria não é o foco principal              |
| **Kafka** | Altíssimo volume, persistência como logs | Operação complexa, consumer procura a mensagem |

---

# Os principais brokers

| Broker       | Prós                                     | Contras                                            |
| ------------ | ---------------------------------------- | -------------------------------------------------- |
| **Redis**    | Simples de usar, multifunções            | Mensageria não é o foco principal                  |
| **Kafka**    | Altíssimo volume, persistência como logs | Operação complexa, consumer procura a mensagem     |
| **RabbitMQ** | Versatilidade e flexibilidade            | Mensagem consumida é apagada, armazenamento na RAM |

---

# Os principais brokers

| Broker       | Prós                                     | Contras                                            |
| ------------ | ---------------------------------------- | -------------------------------------------------- |
| **Redis**    | Simples de usar, multifunções            | Mensageria não é o foco principal                  |
| **Kafka**    | Altíssimo volume, persistência como logs | Operação complexa, consumer procura a mensagem     |
| **RabbitMQ** | Versatilidade e flexibilidade            | Mensagem consumida é apagada, armazenamento na RAM |

> Vamos nos aprofundar no funcionamento do RabbitMQ e no protocolo AMQP

---

# Advanced Message Queuing Protocol (AMQP)

- Vamos conversar sobre a versão 0.9.1

> Existe a versão 1.0, mas é completamente diferente da 0.9.1:
> não é um upgrade de versão, é apenas uma outra forma de comunicação

---

# Advanced Message Queuing Protocol (AMQP)

- Vamos conversar sobre a versão 0.9.1
- Nossos atores
  - Producer
  - Exchange
  - Queues
  - Consumer

---

# Advanced Message Queuing Protocol (AMQP)

![RabbitMQ](./assets/rabbitmq.svg)

---

# Tipos de exchange

- O algoritmo de roteamento depende do **tipo** da exchange

---

# Tipos de exchange

| Tipo       | Como roteia                                     |
| ---------- | ----------------------------------------------- |
| **direct** | Match **exato** entre routing key e binding key |

---

# Tipos de exchange

| Tipo       | Como roteia                                     |
| ---------- | ----------------------------------------------- |
| **direct** | Match **exato** entre routing key e binding key |
| **fanout** | Envia a mensagem para **todas** as filas        |

---

# Tipos de exchange

| Tipo       | Como roteia                                         |
| ---------- | --------------------------------------------------- |
| **direct** | Match **exato** entre routing key e binding key     |
| **fanout** | Envia a mensagem para **todas** as filas            |
| **topic**  | Match **parcial** entre a routing key e binding key |

> Ex: restaurante.\* envia para todas as filas que começam com restaurante

---

# Tipos de exchange

| Tipo        | Como roteia                                                   |
| ----------- | ------------------------------------------------------------- |
| **direct**  | Match **exato** entre routing key e binding key               |
| **fanout**  | Envia a mensagem para **todas** as filas                      |
| **topic**   | Match **parcial** entre a routing key e binding key           |
| **headers** | Match pelos **metadados** da mensagem (direct com esteroides) |

---

# Tipos de exchange

| Tipo        | Como roteia                                                   |
| ----------- | ------------------------------------------------------------- |
| **direct**  | Match **exato** entre routing key e binding key               |
| **fanout**  | Envia a mensagem para **todas** as filas                      |
| **topic**   | Match **parcial** entre a routing key e binding key           |
| **headers** | Match pelos **metadados** da mensagem (direct com esteroides) |
| **default** | Igual a direct com a queue == routing key                     |

> Exclusiva do RabbitMQ e não do protocolo

---

# O lado do consumer

- O que acontece depois que a mensagem chega?

---

# O lado do consumer

| Comando  | O que faz                                          |
| -------- | -------------------------------------------------- |
| **ack**  | Mensagem processada com sucesso e removida da fila |
| **nack** | O consumer falhou e não processou a mensagem       |

---

# O lado do consumer

- Existem algumas formas de tratar um nack
  - Mensagem volta para o broker
  - Mensagem vai para a DLQ

- Se o broker acumular muitas mensagens sem serem processadas, perde desempenho, já que o armazenamento é na RAM (back pressure)

---

# Dead Letter Queue (DLQ)

- A fila para onde vão as mensagens que **deram errado**
- Uma mensagem é "dead-lettered" quando:
  - O consumer **rejeita** a mensagem
  - O **TTL** da mensagem expira
- Ela vai pra uma **exchange especial** (DLX) e depois cai na DLQ
- Importante para não perder as mensagens e conseguir fazer uma análise manual para entender o problema

---

# Por que usar RabbitMQ?

- **Open source**: gratuito, comunidade enorme e madura
- **Cloud friendly**: roda em Docker/Kubernetes com imagens pré-prontas
- **Cross language**: clients oficiais em Python, Java, Go, JS, .NET...
- **Segurança**: criptografia TLS + autenticação e controle de acesso
- **Management UI**: painel no browser pra ver filas, mensagens e conexões
- **Plugins**: MQTT, federation, mensagens com delay e muito mais

---

# Finalmente FastStream

![bg right:40% 80%](./assets/faststream_logo.svg)

- Biblioteca para lidar com o sistema de mensageria em Python
- Suporte a diferentes tipos de brokers
- Inspirado no FastAPI (com direito a plugin)
- Serialização dos dados via Pydantic
- Suporte a programação assíncrona
- Suporte a Observabilidade com o OpenTelemetry (entre outros)
- Documentação automática com AsyncAPI

---

# Hello World com FastStream

- Vamos subir nossa instância do RabbitMQ via docker

```sh
$ docker run -d --name my-rabbitmq -p 5672:5672 rabbitmq
```

---

# Hello World com FastStream

- Criar nosso ambiente virtual
  - Use o que você achar mais confortável: uv, poetry, pdm

```sh
$ uv init basic-faststream
```

```sh
$ cd basic-faststream
```

```sh
$ uv venv
```

```sh
$ source .venv/bin/activate
```

---

# Hello World com FastStream

- Baixar as dependências

```sh
$ uv add 'faststream[rabbit,cli]'
```

---

# Hello World com FastStream

```py
from faststream import FastStream
from faststream.rabbit import RabbitBroker

broker = RabbitBroker()
app = FastStream(broker)


@broker.subscriber("test")
async def base_handler(message):
    print(message)
    return
```

```sh
$ faststream run main:app
```

---

# Testando nosso hello world

- Baixando o pytest com suporte a async

```sh
$ uv add pytest-asyncio
```

```py
@pytest.mark.asyncio
async def test_base_handler():
    async with TestRabbitBroker(broker) as br:
        await br.publish('Hello world', queue='test')
        base_handler.mock.assert_called_with('Hello world')
```

---

# Vamos desenvolver nosso restaurante

---

# Vamos desenvolver nosso restaurante

- Uma API web com FastAPI

---

# Vamos desenvolver nosso restaurante

- Uma API web com FastAPI
- Uma exchange do tipo **default**

---

# Vamos desenvolver nosso restaurante

- Uma API web com FastAPI
- Uma exchange do tipo **default**
- Quatro filas:
  - `comida`
  - `bebida`
  - `sobremesa`
  - `pronto`

---

# Vamos desenvolver nosso restaurante

1. Cliente faz `POST /pedido`
2. A API valida, responde ao cliente e publica o pedido na respectiva fila
3. Exchange default roteia pelo nome da fila
4. Cozinheiro consome esse pedido, prepara o pedido e dá `ack`
5. Cozinheiro publica o evento "pedido pronto" na fila `pronto`
6. O garçom consome a fila `pronto` e entrega para o respectivo cliente

---

# Vamos desenvolver nosso restaurante

![Diagrama do fluxo do restaurante](./assets/fluxo.svg)

---

# Vamos desenvolver nosso restaurante

- Fiz o esqueleto do projeto nesse repositório, no diretório `toca-do-coelho`

---

# Vamos desenvolver nosso restaurante

- Agora, só para praticar um pouco, a ideia é conseguir implementar a queue de
  sobremesas
- Os testes fazem parte do desenvolvimento e eu recomendo que sejam feitos
  primeiro, no estilo TDD

---

# Melhorando nosso restaurante

- Vamos imaginar um novo cenário: o restaurante envia os 3 alimentos quando o cliente é um aniversariante
- Como seria a implementação disso usando FastStream?

---

# O ecossistema FastStream

- Retentativas quando o cozinheiro falha → `tenacity`
- Tarefas agendadas → `taskiq-faststream`

---

# Gerenciamento de erros com tenacity

- O [Tenacity](https://tenacity.readthedocs.io/) re-executa o consumer antes de desistir
- Ajuda a enviar mensagens para DLQ se necessário

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@rabbit_router.subscriber("comida")
@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
async def preparar_comida(pedido: Pedido) -> PedidoPronto: ...
```

- 3 tentativas com espera exponencial entre elas
- Esgotou as tentativas?
  - A exceção sobe → mensagem rejeitada → DLQ

---

# Agendamento de tasks com taskiq

- E se o restaurante soltasse uma promoção todo dia ao meio-dia?
- [taskiq-faststream](https://github.com/taskiq-python/taskiq-faststream) publica mensagens em horários agendados

```python
from taskiq_faststream import AppWrapper, StreamScheduler
from taskiq.schedule_sources import LabelScheduleSource

taskiq_app = AppWrapper(app)
taskiq_app.task(
    message={"mesa": 0, "item": "salada"},
    queue="comida",
    schedule=[{"cron": "0 12 * * *"}],
)
```

- Roda num processo próprio: `taskiq scheduler src.agenda:scheduler`

---

# Referências

- [Martin Fowler](https://martinfowler.com/architecture/)
- [Fundamentals of Software Architecture](https://www.amazon.com/Fundamentals-Software-Architecture-Comprehensive-Characteristics/dp/1492043451)
- [Benchmark brokers](https://www.confluent.io/blog/kafka-fastest-messaging-system/)
- [AMQP](https://www.rabbitmq.com/tutorials/amqp-concepts)
- [AMQP 0.9.1 vs 1.0](https://seventhstate.io/amqp-091-vs-1/)
- [Documentação FastStream](https://faststream.ag2.ai/latest/)
- [Arquitetura Orientada a Eventos com FastStream | Live de Python #294](https://www.youtube.com/watch?v=_78VJCs-8DQ&t=3201s)

---

# Muito obrigado e partiu pybar
