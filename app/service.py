from app.repository import Repository
from app.dtos import ProdutoInput
from models.models import Produto


class Service():
    def __init__(self, repository: Repository):
        self.repository = repository

    def produtos(self):
        return self.repository.listar()

# Não sei se produto pode ser adicionado como classe nessa parte do parâmetro
    def adicionar_produto(self, produto: ProdutoInput):

        novo_produto = Produto(nome=produto.nome, preco=produto.preco, quantidade=produto.quantidade)
        
        return self.repository.adicionar(novo_produto)
