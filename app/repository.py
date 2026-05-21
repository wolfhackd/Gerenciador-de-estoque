import os

import pandas as pd
from models.models import Produto


class Repository:
    """
    Camada de persistência que gerencia dados de produtos em arquivo CSV.
    
    Responsável por operações CRUD (Create, Read, Update, Delete) de produtos,
    persistindo os dados em um arquivo CSV local.
    
    Attributes:
        file: DataFrame pandas com os dados dos produtos
        file_name: Nome do arquivo CSV
    
    Example:
        >>> repo = Repository('produtos.csv')
        >>> produtos = repo.listar()
    """
    
    def __init__(self, file_name='produtos.csv'):
        """
        Inicializa o repositório.
        
        Args:
            file_name: Nome do arquivo CSV (cria se não existir)
        """

        if not os.path.exists(file_name):
            self.criar_arquivo(file_name)
        self.file = self.ler_arquivo(file_name)
        self.file_name = file_name
       
    def criar_arquivo(self, file_name='produtos.csv'):
        """
        Cria um arquivo CSV vazio com as colunas padrão.
        
        Args:
            file_name: Nome do arquivo a criar
        """
        df = pd.DataFrame(columns=['sku', 'nome', 'preco', 'quantidade'])
        df.to_csv(file_name, index=False)
        
    def ler_arquivo(self):
        """
        Lê o arquivo CSV e retorna como DataFrame.
        
        Returns:
            DataFrame com os dados do arquivo CSV
        """
        return pd.read_csv(self.file_name)
    
    def listar(self):
        """
        Retorna lista de todos os produtos cadastrados.
        
        Returns:
            Lista de dicionários com dados dos produtos
        """
        return self.file.to_dict(orient='records')

    def adicionar_produto(self, produto: Produto):
        """
        Adiciona um novo produto ao arquivo CSV.
        
        Args:
            produto: Instância de Produto a adicionar
            
        Returns:
            O produto adicionado
        """
        novo_produto = pd.DataFrame([{
            'sku': produto.id,
            'nome': produto.nome,
            'preco': produto.preco,
            'quantidade': produto.quantidade
        }])
        self.file = pd.concat([self.file, novo_produto], ignore_index=True)
        self.file.to_csv(self.file_name, index=False)
        return produto
    
    def adicionar_estoque(self, sku, quantidade: int):
        index = self.file[self.file['sku'] == sku].index
        
        self.file.loc[index, 'quantidade'] += quantidade
        self.file.to_csv(self.file_name, index=False)
    
    def remover_estoque(self, sku, quantidade: int):
        index = self.file[self.file['sku'] == sku].index

        self.file.loc[index, 'quantidade'] -= quantidade
        self.file.to_csv(self.file_name, index=False)
        return self.file.loc[index, 'quantidade'].values[0]
