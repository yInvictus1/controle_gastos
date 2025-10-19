# models/categoria.py

class Categoria:
    def __init__(self, nome, usuario_id=None, padrao=0, id=None):
        self.id = id
        self.nome = nome
        self.usuario_id = usuario_id
        self.padrao = padrao  # 1 para categorias padrão do sistema, 0 para personalizadas
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'usuario_id': self.usuario_id,
            'padrao': self.padrao
        }
