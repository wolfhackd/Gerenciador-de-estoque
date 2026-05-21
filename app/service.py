from app.repository import Repository
from app.dtos import ProdutoInput
from models.models import Produto


class Service:
    """
    Camada de lógica de negócio e validações.
    
    Responsável por orquestrar as operações de estoque, aplicar regras de negócio
    e validar dados antes de persistir no repositório.
    
    Attributes:
        repository: Instância do repositório para persistência
    
    Example:
        >>> service = Service(repository)
        >>> produto = ProdutoInput(nome="Mouse", preco=50.0, quantidade=10)
        >>> service.adicionar_produto(produto)
    """
    
    def __init__(self, repository: Repository):
        """
        Inicializa o serviço com um repositório.
        
        Args:
            repository: Instância do Repository
        """
        self.repository = repository

    def produtos(self):
        """
        Lista todos os produtos cadastrados.
        
        Returns:
            Lista de dicionários contendo os produtos
        """
        return self.repository.listar()

    def adicionar_produto(self, produto: ProdutoInput):
        """
        Adiciona um novo produto ao sistema.
        
        Args:
            produto: Instância de ProdutoInput com dados do produto
            
        Returns:
            O produto adicionado (instância de Produto)
            
        Raises:
            ValueError: Se um produto com o mesmo SKU já existe
        """
        novo_produto = Produto(nome=produto.nome, preco=produto.preco, quantidade=produto.quantidade)
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == novo_produto.id), None)
        if produto_encontrado:
            raise ValueError("Produto com o mesmo SKU já existe.")

        return self.repository.adicionar_produto(novo_produto)

    def adicionar_estoque(self, sku, quantidade: int):
        """
        Aumenta a quantidade em estoque de um produto.
        
        Args:
            sku: SKU do produto
            quantidade: Quantidade a adicionar
            
        Raises:
            ValueError: Se quantidade é negativa ou produto não existe
        """
        if quantidade < 0:
            raise ValueError("A quantidade a ser adicionada deve ser um número positivo.")
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == sku), None)

        if not produto_encontrado:
            raise ValueError("Produto não encontrado.")
        return self.repository.adicionar_estoque(sku, quantidade)

    def remover_estoque(self, sku, quantidade: int):
        """
        Diminui a quantidade em estoque de um produto (venda).
        
        Args:
            sku: SKU do produto
            quantidade: Quantidade a remover
            
        Returns:
            Nova quantidade em estoque após remoção
            
        Raises:
            ValueError: Se produto não existe, quantidade é negativa ou excede o estoque
        """
        if quantidade < 0:
            raise ValueError("A quantidade a ser removida deve ser um número positivo.")
        
        item = self.repository.listar()
        produto_encontrado = next((produto for produto in item if produto['sku'] == sku), None)

        if not produto_encontrado:
            raise ValueError("Produto não encontrado.")
         
        if quantidade > produto_encontrado['quantidade']:
            raise ValueError("Quantidade solicitada maior do que o estoque disponível.")

        return self.repository.remover_estoque(sku, quantidade)