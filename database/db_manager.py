# database/db_manager.py
import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name='controle_gastos.db'):
        self.db_name = db_name
        self.criar_tabelas()
    
    def conectar(self):
        '''Cria conexão com o banco de dados'''
        return sqlite3.connect(self.db_name)
    
    def criar_tabelas(self):
        '''Cria as tabelas necessárias no banco'''
        conn = self.conectar()
        cursor = conn.cursor()
        
        # Tabela de Usuários
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                senha TEXT NOT NULL
            )
        ''')
        
        # Tabela de Contas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                nome TEXT NOT NULL,
                saldo_inicial REAL DEFAULT 0,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabela de Categorias
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categorias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER,
                nome TEXT NOT NULL,
                padrao INTEGER DEFAULT 0,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabela de Transações
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                conta_id INTEGER NOT NULL,
                categoria_id INTEGER NOT NULL,
                tipo TEXT CHECK(tipo IN ('despesa', 'receita')) NOT NULL,
                valor REAL NOT NULL CHECK(valor > 0),
                data TEXT NOT NULL,
                descricao TEXT,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                FOREIGN KEY (conta_id) REFERENCES contas(id),
                FOREIGN KEY (categoria_id) REFERENCES categorias(id)
            )
        ''')
        
        # Inserir categorias padrão se não existirem
        cursor.execute("SELECT COUNT(*) FROM categorias WHERE padrao = 1")
        if cursor.fetchone() == 0:
            categorias_padrao = [
                ('Alimentação', 1),
                ('Transporte', 1),
                ('Moradia', 1),
                ('Saúde', 1),
                ('Lazer', 1),
                ('Educação', 1),
                ('Outros', 1)
            ]
            cursor.executemany(
                "INSERT INTO categorias (nome, padrao) VALUES (?, ?)",
                categorias_padrao
            )
        
        conn.commit()
        conn.close()
        print("Banco de dados inicializado com sucesso!")
