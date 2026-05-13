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
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == novo_produto.id), None)
        if produto_encontrado:
            raise ValueError("Produto com o mesmo SKU já existe.")

        return self.repository.adicionar_produto(novo_produto)

    def adicionar_estoque(self, sku, quantidade: int):
        if quantidade < 0:
            raise ValueError("A quantidade a ser adicionada deve ser um número positivo.")
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == sku), None)

        if not produto_encontrado:
            raise ValueError("Produto não encontrado.")
        return self.repository.adicionar_estoque(sku, quantidade)

    def remover_estoque(self, sku, quantidade: int):

        if quantidade < 0:
            raise ValueError("A quantidade a ser removida deve ser um número positivo.")
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == sku), None)

        if not produto_encontrado:
            raise ValueError("Produto não encontrado.")
        
        if quantidade > produto_encontrado['quantidade']:
            raise ValueError("Quantidade solicitada maior do que o estoque disponível.")

        return self.repository.remover_estoque(sku, quantidade)