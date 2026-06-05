from http import HTTPStatus

from fastapi import FastAPI
from faststream.rabbit import ExchangeType, RabbitExchange
from faststream.rabbit.fastapi import RabbitRouter

from src.schemas import Aniversariante, Pedido, PedidoPronto

app = FastAPI(title="Toca do Coelho")
rabbit_router = RabbitRouter()
app.include_router(rabbit_router)

DB: list[PedidoPronto] = []

aniversario = RabbitExchange("aniversario", type=ExchangeType.FANOUT)


@app.post("/pedido", status_code=HTTPStatus.CREATED)
async def criar_pedido(pedido: Pedido) -> str:
    await rabbit_router.broker.publish(pedido, queue=pedido.queue)

    return "Pedido recebido"


@app.get("/pedido", status_code=HTTPStatus.OK)
async def listar_pedidos() -> list[PedidoPronto]:
    return DB[-10:]


@app.post("/aniversario", status_code=HTTPStatus.CREATED)
async def festa_de_aniversario(aniversariante: Aniversariante) -> str:
    await rabbit_router.broker.publish(aniversariante, exchange=aniversario)

    return "Festa a caminho!"
