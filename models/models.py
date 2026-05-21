from dataclasses import dataclass
import uuid


@dataclass
class Produto:
    """
    Modelo de domínio que representa um Produto no estoque.
    
    Attributes:
        nome: Nome do produto
        preco: Preço unitário do produto
        quantidade: Quantidade em estoque
        id: SKU único do produto (gerado automaticamente via UUID4)
    """
    nome: str
    preco: float
    quantidade: int
    id: str = str(uuid.uuid4())
