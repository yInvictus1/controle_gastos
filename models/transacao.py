# models/transacao.py
from datetime import datetime

class Transacao:
    def __init__(self, usuario_id, conta_id, categoria_id, tipo, valor, data, descricao='', id=None):
        self.id = id
        self.usuario_id = usuario_id
        self.conta_id = conta_id
        self.categoria_id = categoria_id
        self.tipo = tipo  # 'despesa' ou 'receita'
        self.valor = valor
        self.data = data
        self.descricao = descricao
        
        # Validações
        self.validar()
    
    def validar(self):
        '''Valida os dados da transação'''
        if self.valor <= 0:
            raise ValueError("O valor deve ser maior que zero")
        
        if self.tipo not in ['despesa', 'receita']:
            raise ValueError("Tipo deve ser 'despesa' ou 'receita'")
        
        # Validar formato da data
        try:
            datetime.strptime(self.data, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Data inválida. Use o formato YYYY-MM-DD")
    
    def to_dict(self):
        '''Retorna transação como dicionário'''
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'conta_id': self.conta_id,
            'categoria_id': self.categoria_id,
            'tipo': self.tipo,
            'valor': self.valor,
            'data': self.data,
            'descricao': self.descricao
        }
