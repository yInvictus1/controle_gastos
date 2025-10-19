# main.py
from database.db_manager import DatabaseManager
from controllers.transacao_controller import TransacaoController
from controllers.categoria_controller import CategoriaController
from controllers.conta_controller import ContaController

def exemplo_uso():
    '''Exemplo de uso do sistema via terminal'''
    
    # Inicializar banco de dados
    print("=== Sistema de Controle de Gastos Pessoais ===\n")
    db = DatabaseManager()
    
    # Criar controllers
    transacao_ctrl = TransacaoController()
    categoria_ctrl = CategoriaController()
    conta_ctrl = ContaController()
    
    # Para simplificar, vamos usar usuario_id = 1 (você pode implementar login depois)
    usuario_id = 1
    
    # Menu principal
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Criar Conta")
        print("2. Listar Contas")
        print("3. Adicionar Transação")
        print("4. Listar Transações")
        print("5. Listar Categorias")
        print("6. Criar Categoria")
        print("0. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            nome_conta = input("Nome da conta: ")
            saldo = float(input("Saldo inicial (0 se não tiver): "))
            sucesso, msg = conta_ctrl.criar_conta(usuario_id, nome_conta, saldo)
            print(msg)
        
        elif opcao == "2":
            contas = conta_ctrl.listar_contas(usuario_id)
            print("\n=== SUAS CONTAS ===")
            for conta in contas:
                saldo_atual = conta_ctrl.calcular_saldo_atual(conta)  # Verifique se 'conta' é o ID correto
                print(f"ID: {conta} | {conta} | Saldo: R$ {saldo_atual:.2f}")
        
        elif opcao == "3":
            # Mostrar contas disponíveis
            contas = conta_ctrl.listar_contas(usuario_id)
            print("\nContas disponíveis:")
            for c in contas:
                print(f"  {c} - {c}")
            conta_id = int(input("ID da conta: "))
            
            # Mostrar categorias
            categorias = categoria_ctrl.listar_categorias(usuario_id)
            print("\nCategorias disponíveis:")
            for cat in categorias:
                print(f"  {cat} - {cat}")
            categoria_id = int(input("ID da categoria: "))
            
            tipo = input("Tipo (despesa/receita): ").lower()
            valor = float(input("Valor: "))
            data = input("Data (YYYY-MM-DD): ")
            descricao = input("Descrição: ")
            
            sucesso, msg = transacao_ctrl.criar_transacao(
                usuario_id, conta_id, categoria_id, tipo, valor, data, descricao
            )
            print(msg)
        
        elif opcao == "4":
            transacoes = transacao_ctrl.listar_transacoes(usuario_id)
            print("\n=== SUAS TRANSAÇÕES ===")
            for t in transacoes:
                tipo_symbol = "🔴" if t == "despesa" else "🟢"
                print(f"{tipo_symbol} {t} | {t} | R$ {t:.2f} | {t}")
        
        elif opcao == "5":
            categorias = categoria_ctrl.listar_categorias(usuario_id)
            print("\n=== CATEGORIAS ===")
            for cat in categorias:
                tipo_cat = "(Padrão)" if cat == 1 else "(Personalizada)"
                print(f"ID: {cat} | {cat} {tipo_cat}")
        
        elif opcao == "6":
            nome_cat = input("Nome da nova categoria: ")
            sucesso, msg = categoria_ctrl.criar_categoria(nome_cat, usuario_id)
            print(msg)
        
        elif opcao == "0":
            print("\nEncerrando sistema...")
            break
        
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    exemplo_uso()
