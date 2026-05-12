from dataclasses import dataclass
import uuid


@dataclass
class Produto():
    nome: str
    preco: float
    quantidade: int
    id: str = str(uuid.uuid4())
