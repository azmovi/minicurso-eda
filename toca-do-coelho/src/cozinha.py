from asyncio import sleep


from src.schemas import (
    Aniversariante,
    Bebida,
    Comida,
    Sobremesa,
    Pedido,
    PedidoPronto,
)
from src.app import DB, aniversario, rabbit_router


@rabbit_router.subscriber("comida")
@rabbit_router.subscriber(queue="", exchange=aniversario)
@rabbit_router.publisher("pronto")
async def preparar_comida(pedido: Pedido | Aniversariante) -> PedidoPronto:
    await sleep(5)
    if isinstance(pedido, Aniversariante):
        return PedidoPronto(mesa=pedido.mesa, item=Comida.HAMBÚRGUER)
    return PedidoPronto(**pedido.model_dump())


@rabbit_router.subscriber("bebida")
@rabbit_router.subscriber(queue="", exchange=aniversario)
@rabbit_router.publisher("pronto")
async def preparar_bebida(pedido: Pedido | Aniversariante) -> PedidoPronto:
    await sleep(3)
    if isinstance(pedido, Aniversariante):
        return PedidoPronto(mesa=pedido.mesa, item=Bebida.REFRIGERANTE)
    return PedidoPronto(**pedido.model_dump())


@rabbit_router.subscriber("sobremesa")
@rabbit_router.subscriber(queue="", exchange=aniversario)
@rabbit_router.publisher("pronto")
async def preparar_sobremesa(pedido: Pedido | Aniversariante) -> PedidoPronto:
    await sleep(4)
    if isinstance(pedido, Aniversariante):
        return PedidoPronto(mesa=pedido.mesa, item=Sobremesa.BOLO)
    return PedidoPronto(**pedido.model_dump())


@rabbit_router.subscriber("pronto")
async def entregar_pedido(pedido: PedidoPronto) -> PedidoPronto:
    """
    Não consegui pensar em ideias boas para esse carinha então so vou armazenar no "banco"
    """
    DB.append(pedido)
    return pedido
