def menu_dos():
    largura = 60

    print("+" + "-"*largura + "+")
    print("|{:^60}|".format("SISTEMA BANCÁRIO - MENU PRINCIPAL"))
    print("+" + "-"*largura + "+")
    print("| {:<59}|".format("[1] Saldo"))
    print("| {:<59}|".format("[2] Depósito"))
    print("| {:<59}|".format("[3] Saque"))
    print("| {:<59}|".format("[4] Adicionar novo cliente"))
    print("| {:<59}|".format("[5] Criar conta corrente"))
    print("| {:<59}|".format("[0] Sair"))
    print("+" + "-"*largura + "+")

client_list = [
    {98765432188: {'name': 'Paulo Henrique Souza', 'birth_data': '17/12/1983', 'full_address': 'Rua das Pirâmides - 05 - Egito - Alexania/GO', 'current_account': True, 'balance': 1200.0, 'limit': 600.0}},
    {12345678901: {'name': 'Maria Clara Fernandes', 'birth_data': '10/03/1990', 'full_address': 'Av. Central - 100 - Centro - Goiânia/GO', 'current_account': True, 'balance': 2500.0, 'limit': 800.0}},
    {22345678902: {'name': 'João Pedro Martins', 'birth_data': '22/07/1985', 'full_address': 'Rua das Flores - 22 - Jardim - Brasília/DF', 'current_account': True, 'balance': 900.0, 'limit': 500.0}},
    {32345678903: {'name': 'Ana Beatriz Lima', 'birth_data': '05/11/1992', 'full_address': 'Rua das Acácias - 12 - Sul - Palmas/TO', 'current_account': True, 'balance': 3100.0, 'limit': 1000.0}},
    {42345678904: {'name': 'Carlos Eduardo Moreira', 'birth_data': '14/05/1978', 'full_address': 'Quadra 7 - Lote 8 - Norte - Anápolis/GO', 'current_account': True, 'balance': 760.0, 'limit': 400.0}},
    {52345678905: {'name': 'Juliana Ribeiro Costa', 'birth_data': '30/09/1989', 'full_address': 'Rua Alfa - 45 - Setor Oeste - Goiânia/GO', 'current_account': True, 'balance': 1800.0, 'limit': 700.0}},
    {62345678906: {'name': 'Rafael Augusto Nunes', 'birth_data': '19/01/1980', 'full_address': 'Rua Beta - 77 - Centro - Aparecida de Goiânia/GO', 'current_account': True, 'balance': 420.0, 'limit': 300.0}},
    {72345678907: {'name': 'Fernanda Cristina Duarte', 'birth_data': '28/04/1995', 'full_address': 'Travessa Azul - 18 - Vista Alegre - Goiânia/GO', 'current_account': True, 'balance': 5000.0, 'limit': 1500.0}},
    {82345678908: {'name': 'Marcos Vinícius Andrade', 'birth_data': '11/02/1982', 'full_address': 'Rua do Sol - 99 - Oeste - Rio Verde/GO', 'current_account': True, 'balance': 650.0, 'limit': 350.0}},
    {92345678909: {'name': 'Patrícia Gomes Figueiredo', 'birth_data': '07/08/1988', 'full_address': 'Rua das Palmeiras - 08 - Jardim Europa - Goiânia/GO', 'current_account': True, 'balance': 2600.0, 'limit': 900.0}},
    {11345678900: {'name': 'Leonardo Silva Barros', 'birth_data': '25/12/1991', 'full_address': 'Rua Bambu - 44 - Centro - Itumbiara/GO', 'current_account': True, 'balance': 1450.0, 'limit': 600.0}},
    {21345678910: {'name': 'Aline Torres Mendes', 'birth_data': '03/06/1987', 'full_address': 'Rua Cedro - 12 - Vila Nova - Goiânia/GO', 'current_account': True, 'balance': 3200.0, 'limit': 1200.0}},
    {31345678911: {'name': 'Thiago Moura Batista', 'birth_data': '16/10/1993', 'full_address': 'Av. das Américas - 200 - Centro - Caldas Novas/GO', 'current_account': True, 'balance': 890.0, 'limit': 450.0}},
    {41345678912: {'name': 'Larissa Queiroz Pinto', 'birth_data': '09/01/1984', 'full_address': 'Rua Pérola - 06 - Setor Bueno - Goiânia/GO', 'current_account': True, 'balance': 2750.0, 'limit': 850.0}},
    {51345678913: {'name': 'Ricardo Monteiro Vasconcelos', 'birth_data': '21/03/1979', 'full_address': 'Rua Cristal - 33 - Centro - Jataí/GO', 'current_account': True, 'balance': 1300.0, 'limit': 550.0}}
]
    

def new_client(*, client_list):

    # Coletar CPF e verificar se já esta cadastrado
    cpf = int(input('CPF do ciente sem traços e pontos *33322211100*: '))

    for item in client_list:
        if cpf in item:
            print(f"❌ O CPF {cpf} já está cadastrado.")
            return

    else:
        name = str(input('Nome do cliente: '))
        birth_data = str(input('Data de nascimento do cliente*00/00/0000*: '))
        public_place = str(input('Logradouro da residencia do cliente: '))
        number_house = int(input('Número de casa da residencia do cliente: '))
        neighborhood = str(input('Bairo da residencia do cliente: '))
        city = str(input('Cidade da residencia do cliente: '))
        state_acronym = str(
            input('Sigla do estado da residencia do cliente: '))

        # tratamento do endereço
        full_address = str(public_place + " - " + str(number_house) +
                           " - " + neighborhood + " - " + city + "/" + state_acronym)

        new_client_data = {cpf: {
            "name": name,
            "birth_data": birth_data,
            "full_address": full_address,
            "current_account": bool,
            "number_account": int,
            "balance": 0,
            "limit": 0,
        }}

        client_list.append(new_client_data)
        return client_list

def new_account(*, client_list):

    # Verificar se o cpf esta cadastrado na base de clientes
    cpf = int(input('CPF do ciente sem traços e pontos *33322211100*: '))

    for item in client_list:
        if cpf in item and item[cpf]['current_account'] == False:

            data = item[cpf]
            print("+" + "-"*60 + "+")
            print("|{:^60}|".format("REGISTRO DO USUÁRIO"))
            print("+" + "-"*60 + "+")
            print("| {:<59}|".format(f"CPF: {cpf}"))
            print("| {:<59}|".format(f"Nome: {data['name']}"))
            print("| {:<59}|".format(f"Nascimento: {data['birth_data']}"))
            print("| {:<59}|".format(f"Endereço: {data['full_address']}"))
            account= "Sim" if data['current_account'] else "Não"
            print("| {:<59}|".format(f"Conta Corrente abilitada: {account}"))
            print("+" + "-"*60 + "+")

            enable_account = input("|{:<1}".format(f"Habilitar conta corrente para {data['name']} [S/N]?")).strip().upper()
            enable_account = True if enable_account == 'S' else  False
            print("+" + "-"*60 + "+")

            if enable_account:
                initial_deposit = float(input('Qual o valor do pedosito Inicial? R$ '))
                initial_credit_limit = float(input('Qual o valor do limite de crédito? R$ '))

                new_account_enable ={
                    
                    "current_account":enable_account,
                    "number_account": int,
                    "balance": initial_deposit,
                    "limit": initial_credit_limit,

                }

                item[cpf].update(new_account_enable)

                
                print("+" + "-"*60 + "+")
                print("|{:^60}|".format("OPERACÃO REALIZADA COM SUCESSO"))
                print("+" + "-"*60 + "+")
                print("| {:<59}|".format(f"Saldo da conta: R$ {item[cpf]['balance']:,.2f}"))
                print("| {:<59}|".format(f"Crédito disponível: R$ {item[cpf]['limit']:,.2f}"))
                print("| {:<59}|".format(f"Total disponível para saque: R$ {item[cpf]['balance'] + item[cpf]['limit']:,.2f}"))
                print("+" + "-"*60 + "+")

                return client_list
            
               

    else:
        print(f'O cliente com cpf: {cpf} não esta cadastrado. Realize o cadastro por meio da opção [4] do menu!')
        return

def bank_balance(*, client_list):
    
    cpf = int(input('CPF do ciente sem traços e pontos *33322211100*: '))

    for item in client_list:
        if cpf in item and item[cpf]['current_account'] == True:

            data = item[cpf]
            print("+" + "-"*60 + "+")
            print("|{:^60}|".format("SALDO BANCÁRIO"))
            print("+" + "-"*60 + "+")
            print("| {:<59}|".format(f"CPF: {cpf}"))
            print("| {:<59}|".format(f"Nome: {data['name']}"))
            print("| {:<59}|".format(f"Saldo da conta: R$ {data['balance']:,.2f}"))
            print("| {:<59}|".format(f"Crédito disponível: R$ {data['limit']:,.2f}"))
            print("| {:<59}|".format(f"Total disponível para saque: R$ {data['balance'] + data['limit']:,.2f}"))
            print("+" + "-"*60 + "+")

            return

    else:
        print(f'O cliente com cpf: {cpf} não esta cadastrado ou não possui conta corrente. Realize o cadastro por meio da opção [4] do menu!')
        return    

def bank_withdraw(*, client_list):
    cpf = int(input('CPF do ciente sem traços e pontos *33322211100*: '))

    for item in client_list:
        if cpf in item and item[cpf]['current_account'] == True:
            amount_withdraw = float(input('Qual o valor do saque? R$ '))

            total_available = item[cpf]['balance'] + item[cpf]['limit']

            if amount_withdraw > total_available:
                print("+" + "-"*60 + "+")
                print("|{:^60}|".format("SALDO INSUFICIENTE PARA SAQUE"))
                print("+" + "-"*60 + "+")
                print("| {:<59}|".format(f"Saldo da conta: R$ {item[cpf]['balance']:,.2f}"))
                print("| {:<59}|".format(f"Crédito disponível: R$ {item[cpf]['limit']:,.2f}"))
                print("| {:<59}|".format(f"Total disponível para saque: R$ {total_available:,.2f}"))
                print("+" + "-"*60 + "+")
                return

            else:
                # Lógica para saque
                if amount_withdraw <= item[cpf]['balance']:
                    item[cpf]['balance'] -= amount_withdraw
                else:
                    remaining_withdraw = amount_withdraw - item[cpf]['balance']
                    item[cpf]['balance'] = 0
                    item[cpf]['limit'] -= remaining_withdraw

                print("+" + "-"*60 + "+")
                print("|{:^60}|".format("SAQUE REALIZADO COM SUCESSO"))
                print("+" + "-"*60 + "+")
                print("| {:<59}|".format(f"Novo saldo da conta: R$ {item[cpf]['balance']:,.2f}"))
                print("| {:<59}|".format(f"Novo crédito disponível: R$ {item[cpf]['limit']:,.2f}"))
                print("| {:<59}|".format(f"Total disponível para saque: R$ {item[cpf]['balance'] + item[cpf]['limit']:,.2f}"))
                print("+" + "-"*60 + "+")

                return client_list

def bank_deposit(*, client_list):
    cpf = int(input('CPF do ciente sem traços e pontos *33322211100*: '))

    for item in client_list:
        if cpf in item and item[cpf]['current_account'] == True:
            amount_deposit = float(input('Qual o valor do depósito? R$ '))

            item[cpf]['balance'] += amount_deposit

            print("+" + "-"*60 + "+")
            print("|{:^60}|".format("DEPÓSITO REALIZADO COM SUCESSO"))
            print("+" + "-"*60 + "+")
            print("| {:<59}|".format(f"Novo saldo da conta: R$ {item[cpf]['balance']:,.2f}"))
            print("| {:<59}|".format(f"Crédito disponível: R$ {item[cpf]['limit']:,.2f}"))
            print("| {:<59}|".format(f"Total disponível para saque: R$ {item[cpf]['balance'] + item[cpf]['limit']:,.2f}"))
            print("+" + "-"*60 + "+")

            return client_list

while True:

    menu_dos()

    select = int(input("Selecione uma opção: "))

    if select ==1:
        bank_balance(client_list=client_list)
    
    if select == 2:
        bank_deposit(client_list=client_list)

    if select == 3:
        bank_withdraw(client_list=client_list)

    if select == 4:

        new_client(client_list=client_list)

    if select == 5:
        new_account(client_list=client_list)

    if select == 0:
        print("+" + "-"*60 + "+")
        print("|{:^60}|".format("Obrigado por utilizar nosso sistema bancário."))
        print("|{:^60}|".format("Até logo!"))
        print("+" + "-"*60 + "+")
        break