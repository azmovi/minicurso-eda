from datetime import date, timedelta
from http import HTTPStatus
import pytest


from src.cozinha import (
    preparar_comida,
    preparar_bebida,
    entregar_pedido,
    preparar_sobremesa,
)


@pytest.mark.asyncio
async def test_pedindo_uma_comida_deve_retorna_pedido_recebido(client):
    # Arrange
    pedido = {"mesa": 1, "item": "salada"}

    # Act
    response = client.post("/pedido", json=pedido)

    # Assert
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == "Pedido recebido"

    preparar_comida.mock.assert_called_once_with(pedido)
    entregar_pedido.mock.assert_called_once_with(pedido)


@pytest.mark.asyncio
async def test_pedindo_uma_bebida_deve_retorna_pedido_recebido(client):
    # Arrange
    pedido = {"mesa": 1, "item": "refrigerante"}

    # Act
    response = client.post("/pedido", json=pedido)

    # Assert
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == "Pedido recebido"

    preparar_bebida.mock.assert_called_once_with(pedido)
    entregar_pedido.mock.assert_called_once_with(pedido)


@pytest.mark.asyncio
async def test_pedido_com_tipo_invalido_retorna_pedido_invalido(client):
    # Arrange
    pedido = {"mesa": 1, "item": "pizza"}

    # Act
    response = client.post("/pedido", json=pedido)

    # Assert
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY

    preparar_comida.mock.assert_not_called()
    preparar_bebida.mock.assert_not_called()
    entregar_pedido.mock.assert_not_called()


@pytest.mark.asyncio
async def test_pedido_de_um_aniversariante_mas_nao_e_o_aniversario_dele(client):
    # Arrange
    amanha = date.today() + timedelta(days=1)
    pedido = {"mesa": 1, "nascimento": str(amanha)}

    # Act
    response = client.post("/aniversario", json=pedido)

    # Assert
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY

    preparar_comida.mock.assert_not_called()
    preparar_bebida.mock.assert_not_called()
    preparar_sobremesa.mock.assert_not_called()
    entregar_pedido.mock.assert_not_called()


@pytest.mark.asyncio
async def test_pedido_de_um_aniversariante_sendo_seu_aniversario(client):
    # Arrange
    hoje = date.today()
    pedido = {"mesa": 1, "nascimento": str(hoje)}

    # Act
    response = client.post("/aniversario", json=pedido)

    # Assert
    assert response.status_code == HTTPStatus.CREATED

    preparar_comida.mock.assert_called_once_with(pedido)
    preparar_bebida.mock.assert_called_once_with(pedido)
    preparar_sobremesa.mock.assert_called_once_with(pedido)
    entregar_pedido.mock.assert_has_calls
