# 📖 Exemplos de Uso - Gerenciador de Estoque

Guia completo com exemplos práticos de como usar o Gerenciador de Estoque em diferentes cenários.

---

## Exemplo 1: Configuração Básica

```python
from app.repository import Repository
from app.service import Service

# Inicialize o repositório (cria produtos.csv se não existir)
repositorio = Repository('produtos.csv')

# Crie o serviço
servico = Service(repositorio)

print("Sistema de estoque inicializado!")
```

---

## Exemplo 2: Cadastrar Produtos

```python
from app.dtos import ProdutoInput

# Defina os produtos
produtos_para_adicionar = [
    ProdutoInput(nome="Teclado Mecânico", preco=350.00, quantidade=15),
    ProdutoInput(nome="Monitor 27 polegadas", preco=1200.00, quantidade=8),
    ProdutoInput(nome="Webcam HD", preco=180.00, quantidade=25),
]

# Adicione cada um
for produto_dto in produtos_para_adicionar:
    try:
        produto = servico.adicionar_produto(produto_dto)
        print(f"✅ {produto_dto.nome} cadastrado com SKU: {produto.id}")
    except ValueError as e:
        print(f"❌ Erro ao cadastrar: {e}")
```

**Saída esperada:**
```
✅ Teclado Mecânico cadastrado com SKU: a1b2c3d4-e5f6-4789-a012-b3c4d5e6f7a8
✅ Monitor 27 polegadas cadastrado com SKU: x9y8z7w6-v5u4-3210-f6e5-d4c3b2a1x9y8
✅ Webcam HD cadastrado com SKU: m1n2o3p4-q5r6-7890-s1t2-u3v4w5x6y7z8
```

---

## Exemplo 3: Listar Todos os Produtos

```python
# Obtenha a lista
produtos = servico.produtos()

if not produtos:
    print("Nenhum produto cadastrado.")
else:
    print(f"\n{'Nome':<25} {'Preço':<12} {'Estoque':<10} {'SKU':<36}")
    print("-" * 85)
    for p in produtos:
        print(f"{p['nome']:<25} R$ {p['preco']:<10.2f} {p['quantidade']:<10} {p['sku']}")
```

**Saída esperada:**
```
Nome                      Preço        Estoque    SKU
-----------------------------------------------------------------------------------------------------
Teclado Mecânico          R$ 350.00    15         a1b2c3d4-e5f6-4789-a012-b3c4d5e6f7a8
Monitor 27 polegadas      R$ 1200.00   8          x9y8z7w6-v5u4-3210-f6e5-d4c3b2a1x9y8
Webcam HD                 R$ 180.00    25         m1n2o3p4-q5r6-7890-s1t2-u3v4w5x6y7z8
```

---

## Exemplo 4: Aumentar Estoque

```python
# SKU do teclado que cadastramos
sku_teclado = 'a1b2c3d4-e5f6-4789-a012-b3c4d5e6f7a8'

try:
    # Adicionar 10 unidades
    servico.adicionar_estoque(sku_teclado, 10)
    print(f"✅ 10 unidades adicionadas ao estoque")
    
    # Mostrar novo estoque
    produtos = servico.produtos()
    teclado = next(p for p in produtos if p['sku'] == sku_teclado)
    print(f"Novo estoque: {teclado['quantidade']} unidades")
    
except ValueError as e:
    print(f"❌ Erro: {e}")
```

**Saída esperada:**
```
✅ 10 unidades adicionadas ao estoque
Novo estoque: 25 unidades
```

---

## Exemplo 5: Remover Estoque

```python
sku_monitor = 'x9y8z7w6-v5u4-3210-f6e5-d4c3b2a1x9y8'

try:
    # Remover 3 unidades (venda)
    novo_estoque = servico.remover_estoque(sku_monitor, 3)
    print(f"✅ Venda registrada!")
    print(f"Estoque restante: {novo_estoque} unidades")
    
except ValueError as e:
    print(f"❌ Erro na venda: {e}")
```

**Saída esperada:**
```
✅ Venda registrada!
Estoque restante: 5 unidades
```

---

## Exemplo 6: Tratamento de Erros

### Erro 1: Produto Duplicado

```python
produto_duplicado = ProdutoInput(
    nome="Teclado Mecânico",
    preco=350.00,
    quantidade=5
)

try:
    servico.adicionar_produto(produto_duplicado)
except ValueError as e:
    print(f"❌ {e}")
    # Output: ❌ Produto com o mesmo SKU já existe.
```

### Erro 2: Produto Não Encontrado

```python
try:
    servico.adicionar_estoque('sku-invalido', 5)
except ValueError as e:
    print(f"❌ {e}")
    # Output: ❌ Produto não encontrado.
```

### Erro 3: Quantidade Negativa

```python
try:
    servico.adicionar_estoque(sku_teclado, -10)
except ValueError as e:
    print(f"❌ {e}")
    # Output: ❌ A quantidade a ser adicionada deve ser um número positivo.
```

### Erro 4: Remover Mais do que Tem em Estoque

```python
try:
    servico.remover_estoque(sku_monitor, 100)  # Tem 5, quer remover 100
except ValueError as e:
    print(f"❌ {e}")
    # Output: ❌ Quantidade solicitada maior do que o estoque disponível.
```

### Erro 5: Validação de Entrada (Pydantic)

```python
from pydantic import ValidationError

try:
    # Preço negativo!
    invalido = ProdutoInput(nome="Produto", preco=-50.0, quantidade=10)
except ValidationError as e:
    print(f"❌ Dados inválidos:")
    for erro in e.errors():
        print(f"  - {erro['loc'][0]}: {erro['msg']}")
    # Output: 
    # ❌ Dados inválidos:
    #   - preco: ensure this value is greater than 0
```

---

## Exemplo 7: Fluxo Completo de Negócio

```python
def sistema_estoque_completo():
    """Simula um dia completo de operações"""
    
    repo = Repository('produtos.csv')
    servico = Service(repo)
    
    print("🏪 SISTEMA DE ESTOQUE - DIA 20/05/2026\n")
    
    # 1. Receber novos produtos
    print("1️⃣ Recebendo novos produtos do fornecedor:")
    novos = [
        ProdutoInput(nome="SSD 1TB", preco=500.00, quantidade=20),
        ProdutoInput(nome="RAM 16GB", preco=300.00, quantidade=15),
    ]
    
    for prod in novos:
        p = servico.adicionar_produto(prod)
        print(f"   ✅ {prod.nome} - SKU: {p.id[:8]}...")
    
    # 2. Realizar vendas
    print("\n2️⃣ Realizando vendas:")
    vendas = [
        ('a1b2c3d4-e5f6-4789-a012-b3c4d5e6f7a8', 3),  # Teclado
        ('x9y8z7w6-v5u4-3210-f6e5-d4c3b2a1x9y8', 1),  # Monitor
    ]
    
    for sku, qtd in vendas:
        try:
            novo_total = servico.remover_estoque(sku, qtd)
            print(f"   ✅ Venda: -{qtd} unidades (Estoque: {novo_total})")
        except ValueError as e:
            print(f"   ❌ {e}")
    
    # 3. Reposição
    print("\n3️⃣ Reposição de estoque baixo:")
    servico.adicionar_estoque('a1b2c3d4-e5f6-4789-a012-b3c4d5e6f7a8', 10)
    print(f"   ✅ Teclado reabastecido com +10 unidades")
    
    # 4. Relatório final
    print("\n4️⃣ RELATÓRIO FINAL DO DIA:")
    print("-" * 80)
    produtos = servico.produtos()
    total_valor = 0
    total_itens = 0
    
    for p in produtos:
        valor_estoque = p['preco'] * p['quantidade']
        total_valor += valor_estoque
        total_itens += p['quantidade']
        print(f"   {p['nome']:<25} | {p['quantidade']:>3} un | R$ {valor_estoque:>10.2f}")
    
    print("-" * 80)
    print(f"   TOTAL: {total_itens} itens | Valor: R$ {total_valor:.2f}")

# Execute
sistema_estoque_completo()
```

---

## Exemplo 8: Integrando com Banco de Dados (Futuro)

```python
# Exemplo de como estender para usar banco de dados

from app.service import Service
from abc import ABC, abstractmethod
from sqlalchemy import create_engine

class RepositoryBase(ABC):
    """Interface que repository deve implementar"""
    
    @abstractmethod
    def listar(self):
        pass
    
    @abstractmethod
    def adicionar_produto(self, produto):
        pass

class RepositorySQL(RepositoryBase):
    """Implementação futura com SQLAlchemy"""
    
    def __init__(self, db_url):
        self.engine = create_engine(db_url)
        # ... inicializar tabelas
    
    def listar(self):
        # ... query SQL
        pass
    
    def adicionar_produto(self, produto):
        # ... insert SQL
        pass

# Uso seria idêntico!
# repo = RepositorySQL('postgresql://user:pass@localhost/estoque')
# service = Service(repo)
# service.adicionar_produto(...)
```

---

## 📊 Resumo de Validações

| Operação | Validação | Erro |
|----------|-----------|------|
| Adicionar Produto | Nome não vazio | `ValidationError` |
| Adicionar Produto | Preço > 0 | `ValidationError` |
| Adicionar Produto | Quantidade ≥ 0 | `ValidationError` |
| Adicionar Produto | SKU único | `ValueError` |
| Adicionar Estoque | SKU existe | `ValueError` |
| Adicionar Estoque | Quantidade > 0 | `ValueError` |
| Remover Estoque | SKU existe | `ValueError` |
| Remover Estoque | Quantidade > 0 | `ValueError` |
| Remover Estoque | Quantidade ≤ estoque | `ValueError` |

---

## 🎯 Dicas e Boas Práticas

1. **Use DTOs**: Sempre use `ProdutoInput` para entrada de dados, nunca classes diretas
2. **Trate exceções**: Sempre envolva em try/except para melhor experiência
3. **Valide de volta**: Após operações, liste para confirmar persistência
4. **Organize SKUs**: Guarde os SKUs dos produtos que cria para referência futura
5. **Escalabilidade**: Está pronto para migrar para DB sem mudar a lógica de negócio

