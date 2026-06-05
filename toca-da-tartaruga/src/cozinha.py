from asyncio import sleep

from src.schemas import Pedido, PedidoPronto


async def preparar_comida(pedido: Pedido) -> PedidoPronto:
    await sleep(5)
    return PedidoPronto(**pedido.model_dump())


async def preparar_bebida(pedido: Pedido) -> PedidoPronto:
    await sleep(3)
    return PedidoPronto(**pedido.model_dump())


COZINHEIROS = {
    "comida": preparar_comida,
    "bebida": preparar_bebida,
}


async def preparar(pedido: Pedido) -> PedidoPronto:
    cozinheiro = COZINHEIROS[pedido.queue]
    return await cozinheiro(pedido)
