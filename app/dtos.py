from pydantic import BaseModel, Field


class ProdutoInput(BaseModel):
    """
    DTO (Data Transfer Object) para validação de entrada de produtos.
    
    Utiliza Pydantic para validar dados antes de processar.
    
    Attributes:
        nome: Nome do produto (min. 1 caractere)
        preco: Preço do produto (deve ser > 0)
        quantidade: Quantidade em estoque (deve ser ≥ 0)
    
    Example:
        >>> produto = ProdutoInput(nome="Mouse", preco=50.0, quantidade=10)
        >>> print(produto.nome)
        'Mouse'
    """
    nome: str = Field(..., min_length=1, description="Nome do produto")
    preco: float = Field(..., gt=0, description="Preço do produto")
    quantidade: int = Field(..., ge=0, description="Quantidade do produto")