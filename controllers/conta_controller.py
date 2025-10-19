# controllers/conta_controller.py
from database.db_manager import DatabaseManager

class ContaController:
    def __init__(self):
        self.db = DatabaseManager()
    
    def criar_conta(self, usuario_id, nome, saldo_inicial=0.0):
        '''Cria uma nova conta'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO contas (usuario_id, nome, saldo_inicial)
                VALUES (?, ?, ?)
            ''', (usuario_id, nome, saldo_inicial))
            conn.commit()
            conn.close()
            
            return True, "Conta criada com sucesso!"
        
        except Exception as e:
            return False, f"Erro ao criar conta: {str(e)}"
    
    def listar_contas(self, usuario_id):
        '''Lista todas as contas do usuário'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, nome, saldo_inicial
                FROM contas
                WHERE usuario_id = ?
            ''', (usuario_id,))
            
            contas = cursor.fetchall()
            conn.close()
            return contas
        
        except Exception as e:
            print(f"Erro ao listar contas: {str(e)}")
            return []
    
    def calcular_saldo_atual(self, conta_id):
        '''Calcula o saldo atual da conta'''
        try:
            conn = self.db.conectar()
            cursor = conn.cursor()
            
            # Buscar saldo inicial
            cursor.execute("SELECT saldo_inicial FROM contas WHERE id = ?", (conta_id,))
            resultado = cursor.fetchone()
            if not resultado:
                return 0.0
            
            saldo = resultado
            
            # Somar receitas e subtrair despesas
            cursor.execute('''
                SELECT tipo, SUM(valor) 
                FROM transacoes 
                WHERE conta_id = ? 
                GROUP BY tipo
            ''', (conta_id,))
            
            for tipo, total in cursor.fetchall():
                if tipo == 'receita':
                    saldo += total
                else:
                    saldo -= total
            
            conn.close()
            return saldo
        
        except Exception as e:
            print(f"Erro ao calcular saldo: {str(e)}")
            return 0.0
