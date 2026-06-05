from datetime import date
from enum import StrEnum

from pydantic import BaseModel, field_validator


class Comida(StrEnum):
    SALADA = "salada"
    HAMBÚRGUER = "hambúrguer"


class Bebida(StrEnum):
    SUCO = "suco"
    REFRIGERANTE = "refrigerante"


class Sobremesa(StrEnum):
    PUDIM = "pudim"
    BOLO = "bolo"


class Pedido(BaseModel):
    mesa: int
    item: Comida | Bebida | Sobremesa

    @property
    def queue(self) -> str:
        return type(self.item).__name__.lower()


class PedidoPronto(Pedido):
    pass


class Aniversariante(BaseModel):
    mesa: int
    nascimento: date

    @field_validator("nascimento")
    @classmethod
    def hoje_e_aniversario(cls, nascimento: date) -> date:
        hoje = date.today()
        if (hoje.day, hoje.month) != (nascimento.day, nascimento.month):
            raise ValueError("hoje não é seu aniversário, volta no dia certo")
        return nascimento
