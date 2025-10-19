# controllers/categoria_controller.py
from database.db_manager import DatabaseManager

class CategoriaController:
    def __init__(self):
        self.db = DatabaseManager()
    
    def listar_categorias(self, usuario_id=None):
        '''Lista todas as categorias (padrão + do usuário)'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            
            if usuario_id:
                cursor.execute('''
                    SELECT id, nome, padrao 
                    FROM categorias 
                    WHERE padrao = 1 OR usuario_id = ?
                    ORDER BY nome
                ''', (usuario_id,))
            else:
                cursor.execute('''
                    SELECT id, nome, padrao 
                    FROM categorias 
                    WHERE padrao = 1
                    ORDER BY nome
                ''')
            
            categorias = cursor.fetchall()
            conn.close()
            return categorias
        
        except Exception as e:
            print(f"Erro ao listar categorias: {str(e)}")
            return []
    
    def criar_categoria(self, nome, usuario_id):
        '''Cria uma nova categoria personalizada'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO categorias (nome, usuario_id, padrao)
                VALUES (?, ?, 0)
            ''', (nome, usuario_id))
            conn.commit()
            conn.close()
            
            return True, "Categoria criada com sucesso!"
        
        except Exception as e:
            return False, f"Erro ao criar categoria: {str(e)}"
