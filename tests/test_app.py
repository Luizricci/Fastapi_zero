from http import HTTPStatus

import pytest
from fastapi.testclient import TestClient

from fastapi_zero.app import app


@pytest.fixture
def client():
    return TestClient(app)


# um teste é obrigatóriamente uma função


def test_root_deve_retornar_ola_mundo(client):

    # Act (oque tem que pegar e executa)
    response = client.get('/')
    # Assert (oque tem que responder)
    assert response.json() == {'message': 'olá mundo py'}


# fazendo o teste do CREATE:


def test_create_user(client):

    response = client.post('/users/', json={'username': 'Alice', 'email': 'Alice@exemple.com', 'password': '123'})

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {'id': 1, 'username': 'Alice', 'email': 'Alice@exemple.com'}
