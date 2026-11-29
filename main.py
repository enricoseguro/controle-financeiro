from decimal import Decimal, InvalidOperation
import sqlite3

def ler_valor(pergunta):
    while True:
        texto = input(pergunta).strip().replace(',', '.')
        
        try:
            valor = Decimal(texto)
        except InvalidOperation:
            print("Digite um valor válido, como 45,90.")
            continue
        if valor.is_finite() and valor >= 0:
            return valor
        
        print("Digite um valor maior ou igual a zero.")
        
def ler_descricao(pergunta):
    while True:
        descricao = input(pergunta).strip()
        
        if descricao:
            return descricao
        
        print("Digite uma descricao para o lançamento.")
  
def formatar_reais(valor):
    return f"R$ {valor:.2f}".replace('.', ',')
      
banco = sqlite3.connect("financeiro.db")

banco.execute("""
    CREATE TABLE IF NOT EXISTS lancamentos (
        id INTEGER PRIMARY KEY,
        tipo TEXT NOT NULL,
        descricao TEXT NOT NULL,
        valor TEXT NOT NULL
    )
""")
banco.commit()

lancamentos = [
    (tipo, descricao, Decimal(valor))
    for tipo, descricao, valor in banco.execute(
        "SELECT tipo, descricao, valor FROM lancamentos ORDER BY id"
    )
]

total_receitas = sum(
    (valor for tipo, _, valor in lancamentos if tipo == "Receita"),
    Decimal("0.00"),
)
total_despesas = sum(
    (valor for tipo, _, valor in lancamentos if tipo == "Despesa"),
    Decimal("0.00")
)

def salvar_lancamento(tipo, descricao, valor):
    banco.execute(
        "INSERT INTO lancamentos (tipo, descricao, valor) VALUES (?, ?, ?)",
        (tipo, descricao, str(valor)),
    )
    banco.commit()

while True:
    print("\n--- Controle Financeiro ---")
    print("1 - Registrar receita")
    print("2 - Registrar despesa")
    print("3 - Consultar saldo")
    print("4 - Ver Extrato")
    print("5 - Excluir lançamento")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        descricao = ler_descricao("Descrição da receita: ")
        valor = ler_valor("Quanto você recebeu? R$ ")
        salvar_lancamento("Receita", descricao, valor)
        total_receitas += valor
        lancamentos.append(("Receita", descricao, valor))
        print("Receita registrada.")
        
    elif opcao == "2":
        descricao = ler_descricao("Descrição da despesa: ")
        valor = ler_valor("Quanto você gastou? R$ ")
        salvar_lancamento("Despesa", descricao, valor)
        total_despesas += valor
        lancamentos.append(("Despesa", descricao, valor))
        print("Despesa registrada.")
        
    elif opcao == "3":
        saldo = total_receitas - total_despesas
        print(f"Total de receitas: {formatar_reais(total_receitas)}")
        print(f"Total de despesas: {formatar_reais(total_despesas)}")
        print(f"Saldo: {formatar_reais(saldo)}")
        
    elif opcao == "4":
        extrato = banco.execute(
            "SELECT id, tipo, descricao, valor FROM lancamentos ORDER BY id"
        ).fetchall()
        
        if not extrato:
            print("Nenhum lançamento registrado.")
            
        else:
            for id_lancamento, tipo, descricao, valor in extrato:
                print(
                    f"#{id_lancamento} | {tipo} | { descricao} | "
                    f"{formatar_reais(Decimal(valor))}"
                )
    elif opcao == "5":
        try:
            id_lancamento = int(input("ID do lancamento (sem o #): "))
        except ValueError:
            print("Digite um ID válido.")
            continue
        
        confirmacao = input(f"Excluir o lançamento #{id_lancamento}? (s/n): ")
        if confirmacao.strip().lower() != "s":
            print("Exclusão cancelada.")
            continue
        
        removido = banco.execute(
            "DELETE FROM lancamentos WHERE id = ? RETURNING tipo, valor",
            (id_lancamento,),
        ).fetchone()
        banco.commit()
        
        if removido is None:
            print("Lançamento não encontrado.")
            
        else:
            tipo, valor = removido
            if tipo == "Receita":
                total_receitas -= Decimal(valor)
            else:
                total_despesas -= Decimal(valor)
                
            print("Lançamento excluído.")
                    
    elif opcao == "0":
        print("Programa encerrado.")
        banco.close()
        break
    
    else:
        print("Opção inválida.")
        
