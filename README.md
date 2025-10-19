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
controle_gastos/
│
├── main.py # Arquivo principal para executar o sistema
│
├── database/
│ ├── init.py
│ └── db_manager.py # Gerenciamento do banco de dados SQLite
│
├── models/
│ ├── init.py
│ ├── usuario.py # Modelo de Usuário
│ ├── conta.py # Modelo de Conta
│ ├── categoria.py # Modelo de Categoria
│ └── transacao.py # Modelo de Transação
│
├── controllers/
│ ├── init.py
│ ├── transacao_controller.py # Lógica de negócio para transações
│ ├── categoria_controller.py # Lógica de negócio para categorias
│ └── conta_controller.py # Lógica de negócio para contas
│
└── views/
├── init.py
└── interface.py # Interface gráfica (Tkinter)

---

## 🚀 Como Executar o Projeto

### 📦 Pré-requisitos
- **Python 3.7+**

### ⚙️ Instalação

Clone o repositório:
```bash
git clone https://github.com/seu-usuario/controle-gastos-pessoais.git
cd controle-gastos-pessoais

## 📁 Estrutura do Projeto

