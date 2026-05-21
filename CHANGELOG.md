# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

---

## [1.0.0] - 2026-05-20

### ✨ Adicionado
- ✅ Módulo de gerenciamento de estoque com arquitetura em camadas
- ✅ Persistência de dados em arquivo CSV
- ✅ Validação de entrada com Pydantic
- ✅ Testes unitários com pytest
- ✅ Documentação completa e exemplos de uso
- ✅ CLI interativo (menu de operações)
- ✅ SKU único gerado automaticamente (UUID4)

### 🎯 Funcionalidades
- **Cadastro de Produtos**: Nome, preço e quantidade inicial
- **Gerenciamento de Estoque**: Adição e remoção de quantidades
- **Listagem de Produtos**: Visualização de todos os produtos cadastrados
- **Validação de Dados**: Uso de Pydantic para validar entradas
- **Persistência**: Dados salvos em CSV (preparado para DB)

### 🧪 Testes
- Teste de listagem de produtos
- Teste de adição de produtos
- Teste de produto duplicado
- Teste de validação de entrada
- Teste de operações de estoque
- Teste de tratamento de erros

### 📚 Documentação
- README.md com guia completo
- EXEMPLOS.md com 8 cenários práticos
- CONTRIBUINDO.md para desenvolvimento futuro
- Docstrings em todo o código
- requirements.txt com dependências

### 🚀 Pronto Para
- Migração para banco de dados (PostgreSQL, MySQL, etc)
- Implementação de API REST (FastAPI, Flask)
- Interface web (Django, Next.js)
- Integração com sistemas ERP

---

## [Futuro]

### Planejado
- [ ] Autenticação de usuários
- [ ] API REST completa
- [ ] Dashboard web
- [ ] Relatórios de estoque
- [ ] Alertas de estoque baixo
- [ ] Histórico de movimentações
- [ ] Multi-tenancy
- [ ] Cache em memória
- [ ] Integração com fornecedores
- [ ] Mobile app
