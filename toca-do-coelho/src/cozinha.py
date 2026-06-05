from asyncio import sleep

from src.schemas import Pedido, PedidoPronto
from src.app import DB, rabbit_router


@rabbit_router.subscriber("comida")
@rabbit_router.publisher("pronto")
async def preparar_comida(pedido: Pedido) -> PedidoPronto:
    await sleep(5)
    return PedidoPronto(**pedido.model_dump())


@rabbit_router.subscriber("bebida")
@rabbit_router.publisher("pronto")
async def preparar_bebida(pedido: Pedido) -> PedidoPronto:
    await sleep(3)
    return PedidoPronto(**pedido.model_dump())


@rabbit_router.subscriber("pronto")
async def entregar_pedido(pedido: PedidoPronto) -> PedidoPronto:
    """
    Não consegui pensar em ideias boas para esse carinha então so vou armazenar no "banco"
    """
    DB.append(pedido)
    return pedido
