# models/conta.py

class Conta:
    def __init__(self, usuario_id, nome, saldo_inicial=0.0, id=None):
        self.id = id
        self.usuario_id = usuario_id
        self.nome = nome
        self.saldo_inicial = saldo_inicial
    
    def to_dict(self):
        '''Retorna conta como dicionário'''
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'nome': self.nome,
            'saldo_inicial': self.saldo_inicial
        }
