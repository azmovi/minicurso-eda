import random

from locust import HttpUser, between, task

CARDAPIO = ["salada", "hambúrguer", "suco", "refrigerante"]


class ClienteDoRestaurante(HttpUser):
    host = "http://localhost:8000"
    wait_time = between(1, 3)

    @task(3)
    def fazer_pedido(self):
        self.client.post(
            "/pedido",
            json={"mesa": random.randint(1, 30), "item": random.choice(CARDAPIO)},
        )

    @task(1)
    def conferir_pedidos(self):
        self.client.get("/pedido")
