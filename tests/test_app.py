from fastapi.testclient import TestClient

from fastapi_zero.app import app

# um teste tem que ser obrigatóriamente uma função


def test_root_deve_retornar_ola_mundo():
    # Arrange (de onde vem)
    client = TestClient(app)
    # Act (oque tem que pegar e executa)
    response = client.get('/')
    # Assert (oque tem que responder)
    assert response.json() == {'message': 'olá mundo py'}
