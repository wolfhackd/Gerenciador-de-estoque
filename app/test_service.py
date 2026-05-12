import pytest
from pydantic import ValidationError

from app.repository import Repository
from app.service import Service
from models.models import Produto
from unittest.mock import MagicMock
from app.dtos import ProdutoInput



def test_listar_produtos():

    produto_teste: Produto = Produto(nome="Produto Teste", preco=10.0, quantidade=5)

    repository_mock = MagicMock(spec=Repository)
    service = Service(repository_mock)

    repository_mock.listar.return_value = [
        {'sku': produto_teste.id, 'nome': produto_teste.nome, 'preco': produto_teste.preco, 'quantidade': produto_teste.quantidade}
    ]

    produtos = service.produtos()

    assert isinstance(produtos, list)
    assert all(isinstance(produto, dict) for produto in produtos)

def test_adicionar_produto():

    produto_teste: Produto = Produto(nome="Produto Teste", preco=10.0, quantidade=5)

    repository_mock = MagicMock(spec=Repository)
    service = Service(repository_mock)

    assert isinstance(produto_teste, Produto)

    service.adicionar_produto(produto_teste)

    repository_mock.listar.return_value = [
        {'sku': produto_teste.id, 'nome': produto_teste.nome, 'preco': produto_teste.preco, 'quantidade': produto_teste.quantidade}
    ]

    produtos_na_lista = service.produtos()

    sku_presente = any(produto_teste.id == produto['sku'] for produto in produtos_na_lista)

    assert produtos_na_lista
    assert sku_presente

def test_adicionar_produto_invalido():

    repository_mock = MagicMock(spec=Repository)
    service = Service(repository_mock)

    with pytest.raises(ValidationError):
        entrada_invalida = ProdutoInput(nome="", preco=-10, quantidade=-5)
        service.adicionar_produto(entrada_invalida)

    repository_mock.adicionar.assert_not_called()

    repository_mock.listar.return_value = []
    assert len(service.produtos()) == 0

