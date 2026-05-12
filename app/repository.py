import os

import pandas as pd
from models.models import Produto


class Repository:
    def __init__(self, file_name='produtos.csv'):

        if not os.path.exists(file_name):
            self.criar_arquivo(file_name)
        self.file = self.ler_arquivo(file_name)
       
    def criar_arquivo(self,file_name='produtos.csv'):
        df = pd.DataFrame(columns=['sku','nome','preco','quantidade'])
        df.to_csv(file_name, index=False)
        
    def ler_arquivo(self,file_name='produtos.csv'):
        return pd.read_csv(file_name)
    
    def listar(self):
        return self.file.to_dict(orient='records')

    def adicionar(self, produto: Produto,file_name='produtos.csv'):
            novo_produto = pd.DataFrame([{
                'sku': produto.id,
                'nome': produto.nome,
                'preco': produto.preco,
                'quantidade': produto.quantidade
            }])
            self.file = pd.concat([self.file, novo_produto], ignore_index=True)
            self.file.to_csv(file_name, index=False)
            return produto
