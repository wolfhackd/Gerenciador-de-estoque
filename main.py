#!/usr/bin/env python3
"""
Exemplo de execução do Gerenciador de Estoque.

Script de demonstração mostrando como usar o sistema completo
com fluxo de operações típicas do dia a dia.
"""

from app.repository import Repository
from app.service import Service
from app.dtos import ProdutoInput


def exibir_menu():
    """Exibe o menu de opções disponíveis."""
    print("\n" + "=" * 50)
    print("📦 GERENCIADOR DE ESTOQUE")
    print("=" * 50)
    print("1. Listar produtos")
    print("2. Adicionar novo produto")
    print("3. Adicionar estoque")
    print("4. Remover estoque (venda)")
    print("5. Sair")
    print("=" * 50)


def listar_produtos(service):
    """Exibe todos os produtos cadastrados."""
    produtos = service.produtos()
    
    if not produtos:
        print("\n❌ Nenhum produto cadastrado.")
        return
    
    print("\n" + "=" * 100)
    print(f"{'Nome':<30} {'Preço':<15} {'Estoque':<10} {'SKU (primeiros 8 caracteres)'}")
    print("=" * 100)
    
    total_valor = 0
    total_itens = 0
    
    for p in produtos:
        valor_estoque = p['preco'] * p['quantidade']
        total_valor += valor_estoque
        total_itens += p['quantidade']
        sku_curto = p['sku'][:8] + "..."
        print(f"{p['nome']:<30} R$ {p['preco']:<13.2f} {p['quantidade']:<10} {sku_curto}")
    
    print("=" * 100)
    print(f"{'TOTAL':<30} R$ {total_valor:<13.2f} {total_itens:<10}")
    print("=" * 100)


def adicionar_novo_produto(service):
    """Permite ao usuário adicionar um novo produto."""
    try:
        nome = input("\n📝 Nome do produto: ").strip()
        if not nome:
            print("❌ Nome não pode estar vazio!")
            return
        
        preco = float(input("💰 Preço do produto: R$ "))
        if preco <= 0:
            print("❌ Preço deve ser maior que zero!")
            return
        
        quantidade = int(input("📦 Quantidade inicial: "))
        if quantidade < 0:
            print("❌ Quantidade não pode ser negativa!")
            return
        
        produto = ProdutoInput(nome=nome, preco=preco, quantidade=quantidade)
        novo_prod = service.adicionar_produto(produto)
        
        print(f"\n✅ Produto cadastrado com sucesso!")
        print(f"   SKU: {novo_prod.id}")
        
    except ValueError as e:
        print(f"❌ Erro: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


def adicionar_estoque(service):
    """Permite aumentar o estoque de um produto."""
    try:
        produtos = service.produtos()
        if not produtos:
            print("\n❌ Nenhum produto cadastrado!")
            return
        
        print("\n📦 Produtos disponíveis:")
        for i, p in enumerate(produtos, 1):
            print(f"{i}. {p['nome']} (Estoque atual: {p['quantidade']})")
        
        escolha = int(input("\nEscolha o número do produto: "))
        if escolha < 1 or escolha > len(produtos):
            print("❌ Opção inválida!")
            return
        
        sku = produtos[escolha - 1]['sku']
        quantidade = int(input("Quantidade a adicionar: "))
        
        if quantidade < 0:
            print("❌ Quantidade deve ser positiva!")
            return
        
        service.adicionar_estoque(sku, quantidade)
        novo_total = service.produtos()[escolha - 1]['quantidade']
        
        print(f"\n✅ Estoque atualizado!")
        print(f"   Novo total: {novo_total} unidades")
        
    except ValueError:
        print("❌ Entrada inválida!")
    except Exception as e:
        print(f"❌ Erro: {e}")


def remover_estoque(service):
    """Permite diminuir o estoque de um produto (venda)."""
    try:
        produtos = service.produtos()
        if not produtos:
            print("\n❌ Nenhum produto cadastrado!")
            return
        
        print("\n🛍️ Produtos disponíveis:")
        for i, p in enumerate(produtos, 1):
            print(f"{i}. {p['nome']} (Estoque: {p['quantidade']})")
        
        escolha = int(input("\nEscolha o número do produto para venda: "))
        if escolha < 1 or escolha > len(produtos):
            print("❌ Opção inválida!")
            return
        
        produto = produtos[escolha - 1]
        sku = produto['sku']
        
        quantidade = int(input(f"Quantidade a vender (máx: {produto['quantidade']}): "))
        
        if quantidade < 0:
            print("❌ Quantidade deve ser positiva!")
            return
        
        novo_total = service.remover_estoque(sku, quantidade)
        
        print(f"\n✅ Venda registrada com sucesso!")
        print(f"   Estoque restante: {novo_total} unidades")
        
    except ValueError as e:
        print(f"❌ Erro: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


def main():
    """Função principal do programa."""
    print("\n🚀 Inicializando Gerenciador de Estoque...")
    
    # Inicializar repositório e serviço
    repository = Repository('produtos.csv')
    service = Service(repository)
    
    print("✅ Sistema iniciado com sucesso!\n")
    
    # Loop do menu
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            listar_produtos(service)
        elif opcao == "2":
            adicionar_novo_produto(service)
        elif opcao == "3":
            adicionar_estoque(service)
        elif opcao == "4":
            remover_estoque(service)
        elif opcao == "5":
            print("\n👋 Encerrando o programa...")
            break
        else:
            print("\n❌ Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
