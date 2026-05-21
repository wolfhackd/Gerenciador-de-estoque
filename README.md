# 📦 Gerenciador de Estoque

Um módulo Python simples, robusto e bem testado para gerenciamento de estoque de pequeno/médio porte. Utiliza arquitetura em camadas (Controller → Service → Repository) com persistência em CSV, podendo ser facilmente integrado a bancos de dados reais.

---

## ✨ Características

- ✅ **Cadastro de Produtos**: Crie novos produtos com SKU único gerado automaticamente
- ✅ **Gerenciamento de Estoque**: Adicione e remova quantidades com validações de segurança
- ✅ **Persistência em CSV**: Dados salvos localmente em formato CSV (facilmente migrável para DB)
- ✅ **Validação de Entrada**: Usando Pydantic para garantir dados válidos
- ✅ **Testes Unitários**: Cobertura abrangente com pytest e mocks
- ✅ **Arquitetura em Camadas**: Separação clara de responsabilidades (Controller → Service → Repository)

---

## 🏗️ Arquitetura

```
app/
├── controller.py      # Interface com usuário/API (futuro)
├── service.py         # Lógica de negócio e validações
├── repository.py      # Persistência de dados (CSV)
├── dtos.py           # Modelos de entrada (Pydantic)
└── test_service.py   # Testes unitários

models/
└── models.py         # Modelos de domínio (Produto)
```

### Fluxo de Dados
```
Controller → Service → Repository → CSV
   ↑          ↓
  DTOs     Validações
```

---

## 🚀 Quick Start

### Instalação

1. **Clone o repositório**
```bash
git clone https://github.com/wolfhackd/Gerenciador-de-estoque.git
cd Gerenciador-de-estoque
```

2. **Crie um ambiente virtual**
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate     # Windows
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

### Uso Básico

```python
from app.repository import Repository
from app.service import Service
from app.dtos import ProdutoInput

# Inicialize
repo = Repository('produtos.csv')
service = Service(repo)

# Adicione um produto
novo_produto = ProdutoInput(
    nome="Notebook Dell",
    preco=3500.00,
    quantidade=10
)
produto_criado = service.adicionar_produto(novo_produto)
print(f"Produto criado com SKU: {produto_criado.id}")

# Aumente o estoque
service.adicionar_estoque(produto_criado.id, 5)

# Liste todos os produtos
produtos = service.produtos()
for p in produtos:
    print(f"{p['nome']} - R$ {p['preco']} - Estoque: {p['quantidade']}")
```

---

## 📚 API Completa

### Service - Métodos Disponíveis

#### `produtos()`
Retorna lista de todos os produtos cadastrados.

```python
lista = service.produtos()
# Retorna: [{'sku': '...', 'nome': '...', 'preco': ..., 'quantidade': ...}, ...]
```

#### `adicionar_produto(produto: ProdutoInput)`
Cadastra um novo produto. Gera SKU único automaticamente.

```python
produto = ProdutoInput(nome="Mouse", preco=50.0, quantidade=20)
novo = service.adicionar_produto(produto)
# Levanta: ValueError se SKU já existe
```

#### `adicionar_estoque(sku: str, quantidade: int)`
Aumenta a quantidade em estoque de um produto.

```python
service.adicionar_estoque('abc-123', 10)
# Levanta: ValueError se produto não existe ou quantidade é negativa
```

#### `remover_estoque(sku: str, quantidade: int)`
Diminui a quantidade em estoque de um produto.

```python
service.remover_estoque('abc-123', 5)
# Levanta: ValueError se quantidade > estoque disponível
```

---

## 🧪 Testes

Execute os testes com pytest:

```bash
pytest app/test_service.py -v
```

**Cobertura de testes:**
- ✅ Listar produtos
- ✅ Adicionar produto (sucesso)
- ✅ Adicionar produto duplicado (erro)
- ✅ Validar entrada inválida (Pydantic)
- ✅ Adicionar estoque (sucesso)
- ✅ Remover estoque (sucesso)
- ✅ Operações com valores negativos (erro)

---

## 📋 Estrutura de Dados

### Produto (CSV)
```
sku,nome,preco,quantidade
a1b2c3d4-e5f6-...,Notebook,3500.00,10
x9y8z7w6-v5u4-...,Mouse,50.00,20
```

### ProdutoInput (Validação)
```python
{
    "nome": str (1+ caracteres),
    "preco": float (> 0),
    "quantidade": int (≥ 0)
}
```

---

## 🔧 Extensões Futuras

- 🔄 **Banco de Dados**: Substituir Repository para usar PostgreSQL/MySQL
- 🌐 **API REST**: Implementar com FastAPI/Flask
- 🎨 **Interface Gráfica**: Tkinter ou web frontend
- 📊 **Relatórios**: Produtos com baixo estoque, movimentação
- 🔐 **Autenticação**: Sistema de usuários e permissões
- 📱 **Mobile**: API para aplicativo mobile

---

## 📦 Dependências

- `pandas`: Manipulação de dados CSV
- `pydantic`: Validação de dados
- `pytest`: Testes unitários

---

## 📝 Exemplos Avançados

Veja o arquivo `EXEMPLOS.md` para casos de uso mais complexos e padrões recomendados.

---

## 👨‍💻 Autor

Desenvolvido como projeto de portfólio de Python e arquitetura de software.

## 📄 Licença

Este projeto é de código aberto e pode ser adaptado para sistemas reais.