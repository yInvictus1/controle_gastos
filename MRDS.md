# Modelagem Relacional de Dados do Sistema (MRDS)
## Sistema de Controle de Gastos

---

## 1. DIAGRAMA ENTIDADE-RELACIONAMENTO (DER)

```
┌─────────────────┐
│    USUARIOS     │
├─────────────────┤
│ PK id           │
│    nome         │
│    email (UK)   │
│    senha        │
└────────┬────────┘
         │
         │ 1
         │
         ├──────────────────┬──────────────────┐
         │                  │                  │
         │ N                │ N                │ N
         │                  │                  │
┌────────┴────────┐  ┌──────┴──────┐  ┌───────┴────────┐
│     CONTAS      │  │  CATEGORIAS │  │   TRANSACOES   │
├─────────────────┤  ├─────────────┤  ├────────────────┤
│ PK id           │  │ PK id       │  │ PK id          │
│ FK usuario_id   │  │ FK usuario_id│  │ FK usuario_id  │
│    nome         │  │    nome     │  │ FK conta_id    │
│    saldo_inicial│  │    padrao   │  │ FK categoria_id│
└────────┬────────┘  └─────────────┘  │    tipo        │
         │                             │    valor       │
         │ 1                           │    data        │
         │                             │    descricao   │
         │ N                           └────────────────┘
         └─────────────────────────────┘
```

---

## 2. DESCRIÇÃO DAS ENTIDADES

### 2.1 USUARIOS
Armazena informações dos usuários do sistema.

**Atributos:**
- `id` (INTEGER) - Chave Primária, Auto Incremento
- `nome` (TEXT) - Nome do usuário, NOT NULL
- `email` (TEXT) - Email do usuário, UNIQUE, NOT NULL
- `senha` (TEXT) - Senha do usuário, NOT NULL

**Restrições:**
- Email deve ser único no sistema
- Todos os campos são obrigatórios

---

### 2.2 CONTAS
Armazena as contas financeiras de cada usuário.

**Atributos:**
- `id` (INTEGER) - Chave Primária, Auto Incremento
- `usuario_id` (INTEGER) - Chave Estrangeira referenciando USUARIOS(id), NOT NULL
- `nome` (TEXT) - Nome da conta, NOT NULL
- `saldo_inicial` (REAL) - Saldo inicial da conta, DEFAULT 0

**Restrições:**
- Cada conta pertence a um único usuário
- Nome da conta é obrigatório
- Saldo inicial padrão é 0

**Relacionamentos:**
- N:1 com USUARIOS (uma conta pertence a um usuário)
- 1:N com TRANSACOES (uma conta pode ter várias transações)

---

### 2.3 CATEGORIAS
Armazena categorias para classificação das transações.

**Atributos:**
- `id` (INTEGER) - Chave Primária, Auto Incremento
- `usuario_id` (INTEGER) - Chave Estrangeira referenciando USUARIOS(id), NULLABLE
- `nome` (TEXT) - Nome da categoria, NOT NULL
- `padrao` (INTEGER) - Indica se é categoria padrão (1) ou personalizada (0), DEFAULT 0

**Categorias Padrão do Sistema:**
1. Alimentação
2. Transporte
3. Moradia
4. Saúde
5. Lazer
6. Educação
7. Outros

**Restrições:**
- Categorias padrão (padrao=1) têm usuario_id NULL
- Categorias personalizadas (padrao=0) devem ter usuario_id preenchido
- Nome é obrigatório

**Relacionamentos:**
- N:1 com USUARIOS (uma categoria personalizada pertence a um usuário)
- 1:N com TRANSACOES (uma categoria pode ser usada em várias transações)

---

### 2.4 TRANSACOES
Armazena todas as transações financeiras (receitas e despesas).

**Atributos:**
- `id` (INTEGER) - Chave Primária, Auto Incremento
- `usuario_id` (INTEGER) - Chave Estrangeira referenciando USUARIOS(id), NOT NULL
- `conta_id` (INTEGER) - Chave Estrangeira referenciando CONTAS(id), NOT NULL
- `categoria_id` (INTEGER) - Chave Estrangeira referenciando CATEGORIAS(id), NOT NULL
- `tipo` (TEXT) - Tipo da transação ('despesa' ou 'receita'), NOT NULL
- `valor` (REAL) - Valor da transação, NOT NULL, CHECK(valor > 0)
- `data` (TEXT) - Data da transação no formato 'YYYY-MM-DD', NOT NULL
- `descricao` (TEXT) - Descrição opcional da transação

**Restrições:**
- Tipo deve ser 'despesa' ou 'receita'
- Valor deve ser maior que zero
- Data deve seguir o formato ISO 'YYYY-MM-DD'
- Todos os campos são obrigatórios, exceto descrição

**Relacionamentos:**
- N:1 com USUARIOS (uma transação pertence a um usuário)
- N:1 com CONTAS (uma transação pertence a uma conta)
- N:1 com CATEGORIAS (uma transação pertence a uma categoria)

---

## 3. RELACIONAMENTOS

### 3.1 USUARIOS → CONTAS (1:N)
- Um usuário pode ter várias contas
- Cada conta pertence a um único usuário
- Cardinalidade: (1,N) - (1,1)

### 3.2 USUARIOS → CATEGORIAS (1:N)
- Um usuário pode criar várias categorias personalizadas
- Categorias padrão não possuem usuário associado
- Cardinalidade: (0,N) - (0,1)

### 3.3 USUARIOS → TRANSACOES (1:N)
- Um usuário pode ter várias transações
- Cada transação pertence a um único usuário
- Cardinalidade: (1,N) - (1,1)

### 3.4 CONTAS → TRANSACOES (1:N)
- Uma conta pode ter várias transações
- Cada transação pertence a uma única conta
- Cardinalidade: (1,N) - (1,1)

### 3.5 CATEGORIAS → TRANSACOES (1:N)
- Uma categoria pode ser usada em várias transações
- Cada transação pertence a uma única categoria
- Cardinalidade: (1,N) - (1,1)

---

## 4. REGRAS DE NEGÓCIO

### 4.1 Regras Gerais
1. Todo usuário deve ter email único no sistema
2. Categorias padrão são compartilhadas por todos os usuários
3. Usuários podem criar categorias personalizadas

### 4.2 Regras para Contas
1. Cada conta deve ter um nome
2. O saldo inicial pode ser zero ou positivo
3. Uma conta não pode ser excluída se houver transações associadas

### 4.3 Regras para Categorias
1. Existem 7 categorias padrão do sistema
2. Categorias padrão não podem ser excluídas ou modificadas
3. Usuários podem criar, editar e excluir suas próprias categorias
4. Uma categoria não pode ser excluída se houver transações associadas

### 4.4 Regras para Transações
1. O valor da transação deve ser sempre maior que zero
2. O tipo deve ser obrigatoriamente 'despesa' ou 'receita'
3. A data deve estar no formato ISO 'YYYY-MM-DD'
4. Toda transação deve estar associada a uma conta, categoria e usuário
5. A descrição é opcional

---

## 5. ÍNDICES E OTIMIZAÇÕES

### 5.1 Índices Recomendados
```sql
-- Índice para buscas por email de usuário
CREATE INDEX idx_usuarios_email ON usuarios(email);

-- Índice para buscas de contas por usuário
CREATE INDEX idx_contas_usuario ON contas(usuario_id);

-- Índice para buscas de categorias por usuário
CREATE INDEX idx_categorias_usuario ON categorias(usuario_id);

-- Índices para buscas de transações
CREATE INDEX idx_transacoes_usuario ON transacoes(usuario_id);
CREATE INDEX idx_transacoes_conta ON transacoes(conta_id);
CREATE INDEX idx_transacoes_data ON transacoes(data);
CREATE INDEX idx_transacoes_tipo ON transacoes(tipo);
```

---

## 6. INTEGRIDADE REFERENCIAL

### 6.1 Chaves Estrangeiras
Todas as relações possuem integridade referencial através de Foreign Keys:

- **CONTAS.usuario_id** → USUARIOS.id
- **CATEGORIAS.usuario_id** → USUARIOS.id
- **TRANSACOES.usuario_id** → USUARIOS.id
- **TRANSACOES.conta_id** → CONTAS.id
- **TRANSACOES.categoria_id** → CATEGORIAS.id

### 6.2 Políticas de Cascata (Sugeridas)
```sql
-- Ao excluir um usuário, excluir suas contas, categorias e transações
ON DELETE CASCADE

-- Ao atualizar o ID de um usuário, atualizar as referências
ON UPDATE CASCADE
```

---

## 7. DICIONÁRIO DE DADOS

### 7.1 Tipos de Dados Utilizados
- **INTEGER**: Números inteiros (IDs, flags booleanos)
- **TEXT**: Textos variáveis (nomes, descrições, emails)
- **REAL**: Números decimais (valores monetários, saldos)

### 7.2 Convenções
- Nomes de tabelas em plural e minúsculas
- Chaves primárias sempre chamadas 'id'
- Chaves estrangeiras no formato 'tabela_id'
- Formato de data: ISO 8601 (YYYY-MM-DD)
- Valores booleanos: 0 (falso) e 1 (verdadeiro)

---

## 8. QUERIES ÚTEIS

### 8.1 Obter saldo atual de uma conta
```sql
SELECT 
    c.nome AS conta,
    c.saldo_inicial + 
    COALESCE(SUM(CASE WHEN t.tipo = 'receita' THEN t.valor ELSE -t.valor END), 0) AS saldo_atual
FROM contas c
LEFT JOIN transacoes t ON c.id = t.conta_id
WHERE c.id = ?
GROUP BY c.id;
```

### 8.2 Resumo de gastos por categoria
```sql
SELECT 
    cat.nome AS categoria,
    SUM(t.valor) AS total_gasto
FROM transacoes t
JOIN categorias cat ON t.categoria_id = cat.id
WHERE t.tipo = 'despesa' AND t.usuario_id = ?
GROUP BY cat.id
ORDER BY total_gasto DESC;
```

### 8.3 Extrato de transações por período
```sql
SELECT 
    t.data,
    t.tipo,
    t.valor,
    t.descricao,
    cat.nome AS categoria,
    c.nome AS conta
FROM transacoes t
JOIN categorias cat ON t.categoria_id = cat.id
JOIN contas c ON t.conta_id = c.id
WHERE t.usuario_id = ? 
    AND t.data BETWEEN ? AND ?
ORDER BY t.data DESC;
```

---

**Versão:** 1.0  
**Data:** Novembro 2025  
**Sistema:** Controle de Gastos Pessoais  
**Tecnologia:** SQLite 3
