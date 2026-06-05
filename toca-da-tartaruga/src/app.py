from http import HTTPStatus

from fastapi import FastAPI

from src.cozinha import preparar
from src.schemas import Pedido, PedidoPronto

app = FastAPI(title="Toca da Tartaruga")

DB: list[PedidoPronto] = []


@app.post("/pedido", status_code=HTTPStatus.CREATED)
async def criar_pedido(pedido: Pedido) -> str:
    pronto = await preparar(pedido)
    DB.append(pronto)

    return "Pedido recebido"


@app.get("/pedido", status_code=HTTPStatus.OK)
async def listar_pedidos() -> list[PedidoPronto]:
    return DB[-10:]
