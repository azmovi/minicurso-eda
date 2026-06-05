from http import HTTPStatus
import pytest


from src.cozinha import preparar_comida, preparar_bebida, entregar_pedido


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
