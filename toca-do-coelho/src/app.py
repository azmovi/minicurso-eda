from http import HTTPStatus

from fastapi import FastAPI
from faststream.rabbit.fastapi import RabbitRouter

from src.schemas import Pedido, PedidoPronto

app = FastAPI(title="Toca do Coelho")
rabbit_router = RabbitRouter()
app.include_router(rabbit_router)

DB: list[PedidoPronto] = []


@app.post("/pedido", status_code=HTTPStatus.CREATED)
async def criar_pedido(pedido: Pedido) -> str:
    await rabbit_router.broker.publish(pedido, queue=pedido.queue)

    return "Pedido recebido"


@app.get("/pedido", status_code=HTTPStatus.OK)
async def listar_pedidos() -> list[PedidoPronto]:
    return DB[-10:]
