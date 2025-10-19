# 💰 Sistema de Controle de Gastos Pessoais

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)

</div>

---

## 📋 Sobre o Projeto

Sistema desenvolvido em **Python** para controle de gastos pessoais, permitindo que usuários registrem, categorizem e acompanhem suas **despesas** e **receitas** do dia a dia.  
O projeto utiliza **SQLite** e segue o padrão arquitetural **MVC (Model-View-Controller)** para melhor organização do código.

---

## ✨ Funcionalidades

✅ Gerenciamento de contas (Carteira, Conta Corrente, Cartão de Crédito)  
✅ Registro de transações (despesas e receitas)  
✅ Categorização automática e personalizada  
✅ Cálculo automático de saldo por conta  
✅ Listagem e filtros de transações  
✅ Validação de dados (valores, datas, tipos)  
✅ 7 categorias padrão pré-configuradas  

⏳ **Em Desenvolvimento:**  
- Relatórios por período  
- Interface gráfica com Tkinter  

⏳ **Planejado:**  
- Exportação de dados em CSV  
- Gráficos e visualizações  

---

## 🛠️ Tecnologias Utilizadas

<div align="center">

**Python** • **SQLite** • **MVC Pattern**

</div>

**Linguagens e Ferramentas:**

- 🐍 **Python 3.7+** — Linguagem principal  
- 💾 **SQLite3** — Banco de dados relacional embutido  
- 🧩 **Padrão MVC** — Arquitetura para separação de responsabilidades  

---

## 📁 Estrutura do Projeto

```
controle_gastos/
│
├── main.py                          # Arquivo principal para executar o sistema
│
├── database/
│   ├── __init__.py
│   └── db_manager.py                # Gerenciamento do banco de dados SQLite
│
├── models/
│   ├── __init__.py
│   ├── usuario.py                   # Modelo de Usuário
│   ├── conta.py                     # Modelo de Conta
│   ├── categoria.py                 # Modelo de Categoria
│   └── transacao.py                 # Modelo de Transação
│
├── controllers/
│   ├── __init__.py
│   ├── transacao_controller.py      # Lógica de negócio para transações
│   ├── categoria_controller.py      # Lógica de negócio para categorias
│   └── conta_controller.py          # Lógica de negócio para contas
│
└── views/
    ├── __init__.py
    └── interface.py                 # Interface gráfica (Tkinter)
```

---

## 🚀 Como Executar o Projeto

### 📦 Pré-requisitos
- **Python 3.7+**

### ⚙️ Instalação

Clone o repositório:
```bash
git clone https://github.com/yInvictus1/controle-gastos-pessoais.git
cd controle-gastos-pessoais
```

Crie a estrutura de pastas e arquivos conforme mostrado na seção **"Estrutura do Projeto"**.

Crie os arquivos `__init__.py`:
```bash
# Linux/Mac
touch database/__init__.py models/__init__.py controllers/__init__.py views/__init__.py

# Windows (PowerShell)
New-Item database/__init__.py, models/__init__.py, controllers/__init__.py, views/__init__.py
```

Execute o sistema:
```bash
python main.py
```

O sistema irá:
- Criar automaticamente o banco de dados `controle_gastos.db`
- Configurar as tabelas necessárias
- Inserir 7 categorias padrão
- Abrir o menu interativo no terminal

---

## 💡 Como Usar

### 1️⃣ Criar uma conta
```
Opção: 1
Nome da conta: Carteira
Saldo inicial: 500.00
```

### 2️⃣ Registrar uma despesa
```
Opção: 3
ID da conta: 1
ID da categoria: 1 (Alimentação)
Tipo: despesa
Valor: 45.50
Data: 2025-10-19
Descrição: Almoço no restaurante
```

### 3️⃣ Visualizar saldo
```
Opção: 2
=== SUAS CONTAS ===
ID: 1 | Carteira | Saldo: R$ 454.50
```

---

## 📊 Modelo de Dados

### Entidades Principais
**Usuário:** ID, Nome, Email, Senha  
**Conta:** ID, Nome, Saldo Inicial, Usuário  
**Categoria:** ID, Nome, Tipo (Padrão/Personalizada)  
**Transação:** ID, Tipo, Valor, Data, Descrição, Relacionamentos  

### Categorias Padrão
🍔 Alimentação | 🚗 Transporte | 🏠 Moradia | 🏥 Saúde | 🎮 Lazer | 📚 Educação | 📦 Outros

---

## 🎓 Conceitos de Programação Aplicados

### Orientação a Objetos
- Classes e métodos  
- Encapsulamento  
- Validações nos modelos  

### Padrão MVC
- **Model:** Representação dos dados  
- **View:** Interface (terminal/Tkinter)  
- **Controller:** Lógica de negócio  

### Banco de Dados
- CRUD (Create, Read, Update, Delete)  
- Foreign Keys  
- JOINs  
- Transações e validações  

---

## 📈 Roadmap

- [x] Estrutura básica MVC  
- [x] Gerenciamento de contas  
- [x] Sistema de categorias  
- [x] Registro de transações  
- [x] Validações de dados  
- [x] Cálculo de saldo  
- [ ] Interface gráfica (Tkinter)  
- [ ] Sistema de autenticação  
- [ ] Relatórios por período  
- [ ] Gráficos com matplotlib  
- [ ] Exportação para CSV/Excel  
- [ ] Filtros avançados  
- [ ] Dashboard resumido  

---

## 🤝 Como Contribuir

Contribuições são bem-vindas! 💡

1. Faça um **fork** do projeto  
2. Crie uma branch:  
   ```bash
   git checkout -b feature/NovaFuncionalidade
   ```
3. Commit suas mudanças:  
   ```bash
   git commit -m "Adiciona nova funcionalidade"
   ```
4. Faça push para a branch:  
   ```bash
   git push origin feature/NovaFuncionalidade
   ```
5. Abra um **Pull Request**

### Sugestões de Contribuição
🐛 Reportar bugs  
💡 Sugerir novas funcionalidades  
📝 Melhorar a documentação  
🎨 Implementar interface gráfica  
📊 Adicionar relatórios e gráficos  
🧪 Criar testes unitários  

---

## 🧪 Testes

Atualmente o projeto não possui testes automatizados.

Frameworks sugeridos:
- `unittest`
- `pytest`

---

## 📚 Recursos de Aprendizado

**Documentações Oficiais**
- [Python 3 (Português)](https://docs.python.org/pt-br/3/)
- [SQLite3 em Python](https://docs.python.org/pt-br/3/library/sqlite3.html)
- [Tkinter](https://docs.python.org/pt-br/3/library/tkinter.html)

**Tutoriais**
- [Padrão MVC em Python](https://realpython.com/python-mvc-web-framework/)
- [SQLite Tutorial](https://www.sqlitetutorial.net/)
- [Python OOP](https://realpython.com/python3-object-oriented-programming/)

---

## 🐛 Problemas Conhecidos

Nenhum problema conhecido até o momento.  
Se encontrar algum, por favor, abra uma **issue**.

---

## 📝 Licença

Este projeto está sob a licença **MIT** — veja o arquivo [LICENSE](LICENSE) para mais detalhes.

```
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 👥 Autores

👨‍💻 **Diego Rosa**  
👨‍💻 **Gabriel Teixeira**

📧 Email: [diegodg22@outlook.com](mailto:diegodg22@outlook.com)  
💼 LinkedIn: [https://www.linkedin.com/in/rdiegosilva](https://www.linkedin.com/in/rdiegosilva)  
🐙 GitHub: [https://github.com/yInvictus1](https://github.com/yInvictus1)

---

<div align="center">

⭐ Se este projeto foi útil para você, **deixe uma estrela!**  
Feito com ❤️ em Python  

[⬆ Voltar ao topo](#-sistema-de-controle-de-gastos-pessoais)

</div>
