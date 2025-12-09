def exibir_deposito(valor, saldo, extrato, /): 
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("\n=== Depósito realizado com sucesso! ===")

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato


def exibir_saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques): 
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato


def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def novo_usuario(clientes):

    cpf = input("Informe o CPF (somente número): ")

    for cliente in clientes:
        if cliente["cpf"] ==  cpf:
            print("Já existe um usuário cadastrado nesse CPF.")
            return
        
    nome_completo = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    usuario = {
        "cpf": cpf, 
        "nome": nome_completo, 
        "data_nascimento": data_nascimento, 
        "endereco": endereco
        }
    
    clientes.append(usuario)

    print("\n=== usuário criado com sucesso! ===")


def cria_conta(agencia, numero_conta, clientes, contas):
    cpf = input("Informe o CPF do usuário: ")

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("\n === Conta criada com sucesso! ===")

            nova_conta = {
                "agencia": agencia,
                "numero_da_conta": numero_conta,
                "cliente": cliente["nome"]
            }

            contas.append(nova_conta)

            break
    
    else:
        print("\n === Usuário não existe no sistema. Cadastre um usuário. === ")


def listar(contas):
    for conta in contas:
        print(f"""
    ========================================          
    Agência: {conta["agencia"]}          
    C/C:     {conta["numero_da_conta"]}
    Titular: {conta["cliente"]}                
    ========================================
        """)


def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    clientes = []
    contas = []


    while True:
        menu = """

    [d]  Depositar
    [s]  Sacar
    [e]  Extrato
    [nu] Cadastrar Usuário
    [cc] Criar Conta 
    [lc] Listar contas
    [q]  Sair
    => """

        opcao = input(menu).lower()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = exibir_deposito(valor, saldo, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato = exibir_saque(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
                         )
            
        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            novo_usuario(clientes)
        
        elif opcao == "cc":
            numero_conta = len(contas) + 1
            conta = cria_conta(AGENCIA, numero_conta, clientes, contas) 

            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar(contas)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


main()