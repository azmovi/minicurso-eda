from enum import StrEnum

from pydantic import BaseModel


class Comida(StrEnum):
    SALADA = "salada"
    HAMBÚRGUER = "hambúrguer"


class Bebida(StrEnum):
    SUCO = "suco"
    refrigerante = "refrigerante"


class Pedido(BaseModel):
    mesa: int
    item: Comida | Bebida

    @property
    def queue(self) -> str:
        return type(self.item).__name__.lower()


class PedidoPronto(Pedido):
    pass
