# 🤝 Contribuindo para o Projeto

Obrigado por se interessar em contribuir! Este documento fornece diretrizes e passos para ajudar no desenvolvimento.

---

## 🏁 Antes de Começar

1. Faça um fork do repositório
2. Clone seu fork localmente
3. Crie uma branch para sua feature (`git checkout -b feature/nova-funcionalidade`)
4. Instale as dependências: `pip install -r requirements.txt`

---

## 💡 Sugestões de Melhorias

### Funcionalidades Ausentes
- [ ] Buscar produto por nome (fuzzy search)
- [ ] Atualizar preço de produto
- [ ] Deletar produtos
- [ ] Filtrar por faixa de preço
- [ ] Alertas de estoque baixo
- [ ] Histórico de movimentações

### Melhorias Técnicas
- [ ] Adicionar logging estruturado
- [ ] Cache de dados em memória
- [ ] Melhorar performance com índices
- [ ] Type hints completos
- [ ] Documentação em docstrings
- [ ] Integração contínua (CI/CD)

### Documentação
- [ ] Diagrama de arquitetura
- [ ] Guia de setup com Docker
- [ ] Guia de deploy
- [ ] API documentation
- [ ] Vídeo tutorial

---

## 🧪 Padrão de Código

### Testes
Toda nova funcionalidade **deve** ter testes:

```bash
# Executar testes
pytest -v

# Com cobertura
pytest --cov=app --cov-report=html
```

### Estilo
- Use Python 3.8+
- Siga PEP 8
- Use type hints quando possível
- Adicione docstrings em funções públicas

### Exemplo de Pull Request

```python
def buscar_produto_por_nome(self, nome: str) -> list[dict]:
    """
    Busca produtos pelo nome (case-insensitive).
    
    Args:
        nome: Nome ou parte do nome a buscar
        
    Returns:
        Lista de produtos que contêm o nome
        
    Raises:
        ValueError: Se nome está vazio
    """
    if not nome.strip():
        raise ValueError("Nome não pode estar vazio")
    
    nome_lower = nome.lower()
    produtos = self.repository.listar()
    return [p for p in produtos if nome_lower in p['nome'].lower()]
```

---

## 📝 Processo de Pull Request

1. **Descreva o que você fez** em detalhes
2. **Referencie issues** relacionadas (`Fixes #123`)
3. **Inclua testes** para suas mudanças
4. **Atualize documentação** se necessário
5. **Execute testes localmente** antes de submeter

---

## ✅ Checklist Antes de Submeter

- [ ] Código segue PEP 8
- [ ] Testes passam (`pytest -v`)
- [ ] Cobertura mantida/aumentada
- [ ] Docstrings adicionadas
- [ ] README atualizado (se necessário)
- [ ] Sem erros de linting
- [ ] Branch atualizada com main

---

## 🐛 Reportando Bugs

Crie uma issue com:
1. **Descrição clara** do bug
2. **Passos para reproduzir**
3. **Resultado esperado**
4. **Resultado atual**
5. **Ambiente** (Python version, SO)

---

## 📚 Referências de Desenvolvimento

- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Type Hints](https://www.python.org/dev/peps/pep-0484/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

---

Obrigado por contribuir! 🎉
