# controllers/transacao_controller.py
from models.transacao import Transacao
from database.db_manager import DatabaseManager

class TransacaoController:
    def __init__(self):
        self.db = DatabaseManager()
    
    def criar_transacao(self, usuario_id, conta_id, categoria_id, tipo, valor, data, descricao=''):
        '''Cria uma nova transação'''
        try:
            # Cria objeto Transacao (já valida os dados)
            transacao = Transacao(usuario_id, conta_id, categoria_id, tipo, valor, data, descricao)
            
            # Salva no banco
            conn = self.db.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO transacoes (usuario_id, conta_id, categoria_id, tipo, valor, data, descricao)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (transacao.usuario_id, transacao.conta_id, transacao.categoria_id, 
                  transacao.tipo, transacao.valor, transacao.data, transacao.descricao))
            
            conn.commit()
            transacao_id = cursor.lastrowid
            conn.close()
            
            return True, f"Transação cadastrada com sucesso! ID: {transacao_id}"
        
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            return False, f"Erro ao criar transação: {str(e)}"
    
    def listar_transacoes(self, usuario_id, filtro_conta=None, filtro_categoria=None, 
                          data_inicio=None, data_fim=None):
        '''Lista transações com filtros opcionais'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            
            query = '''
                SELECT t.id, t.tipo, t.valor, t.data, t.descricao,
                       c.nome as conta, cat.nome as categoria
                FROM transacoes t
                JOIN contas c ON t.conta_id = c.id
                JOIN categorias cat ON t.categoria_id = cat.id
                WHERE t.usuario_id = ?
            '''
            params = [usuario_id]
            
            if filtro_conta:
                query += " AND t.conta_id = ?"
                params.append(filtro_conta)
            
            if filtro_categoria:
                query += " AND t.categoria_id = ?"
                params.append(filtro_categoria)
            
            if data_inicio:
                query += " AND t.data >= ?"
                params.append(data_inicio)
            
            if data_fim:
                query += " AND t.data <= ?"
                params.append(data_fim)
            
            query += " ORDER BY t.data DESC"
            
            cursor.execute(query, params)
            transacoes = cursor.fetchall()
            conn.close()
            
            return transacoes
        
        except Exception as e:
            print(f"Erro ao listar transações: {str(e)}")
            return []
    
    def excluir_transacao(self, transacao_id):
        '''Exclui uma transação'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM transacoes WHERE id = ?", (transacao_id,))
            conn.commit()
            conn.close()
            
            return True, "Transação excluída com sucesso!"
        
        except Exception as e:
            return False, f"Erro ao excluir transação: {str(e)}"
