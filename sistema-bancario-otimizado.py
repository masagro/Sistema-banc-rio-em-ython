menu = """"
[1] Saldo
[2] Deposito
[3] Saque
[4] Adicionar novo cliente
[5] Criar conta corrente

[0] Sair
"""
client_list = [
    {89645213801: {'name': 'Ana', 'birth_data': '12/12/1986', 'full_address': 'Rua Faraó - 58 - Egito - Alexania/GO', 'current_account': False}},
    {58796321458: {'name': 'Bruno', 'birth_data': '01/01/1990','full_address': 'Rua Sol - 10 - Egito - Alexania/GO', 'current_account': False}},
    {12365478901: {'name': 'Carla', 'birth_data': '23/03/1985','full_address': 'Av. das Flores - 25 - Brasil - Brasília/DF', 'current_account': False}},
    {32178965402: {'name': 'Diego', 'birth_data': '15/07/1992','full_address': 'Rua Atlântida - 89 - Grécia - Atenas', 'current_account': False}},
    {95175345609: {'name': 'Eduarda', 'birth_data': '06/06/1988','full_address': 'Rua Pôr do Sol - 12 - Egito - Alexania/GO', 'current_account': False}},
    {78945612378: {'name': 'Felipe', 'birth_data': '27/11/1981','full_address': 'Av. Central - 90 - Brasil - Goiânia/GO', 'current_account': False}},
    {65498732100: {'name': 'Gabriela', 'birth_data': '05/05/1995','full_address': 'Rua Primavera - 33 - França - Paris', 'current_account': False}},
    {85214796333: {'name': 'Henrique', 'birth_data': '08/04/1980','full_address': 'Av. das Palmeiras - 75 - Brasil - Recife/PE', 'current_account': False}},
    {14725836911: {'name': 'Isabela', 'birth_data': '22/08/1993','full_address': 'Rua Verde - 14 - Egito - Alexania/GO', 'current_account': False}},
    {96385274122: {'name': 'João', 'birth_data': '10/12/1987','full_address': 'Rua das Oliveiras - 19 - Grécia - Atenas', 'current_account': False}},
    {25836914733: {'name': 'Karen', 'birth_data': '14/07/1991','full_address': 'Rua Rosa - 88 - Brasil - São Paulo/SP', 'current_account': False}},
    {74185296344: {'name': 'Lucas', 'birth_data': '30/10/1989','full_address': 'Av. Nilo - 47 - Egito - Alexania/GO', 'current_account': False}},
    {36925814755: {'name': 'Mariana', 'birth_data': '12/01/1997','full_address': 'Rua das Estrelas - 101 - França - Lyon', 'current_account': False}},
    {15935748666: {'name': 'Nicolas', 'birth_data': '05/02/2084','full_address': 'Rua Azul - 07 - Egito - Alexania/GO', 'current_account': False}},
    {75395185277: {'name': 'Olívia', 'birth_data': '09/11/1999','full_address': 'Av. Marítima - 56 - Brasil - Salvador/BA', 'current_account': False}},
    {98765432188: {'name': 'Paulo', 'birth_data': '17/12/1983', 'full_address': 'Rua das Pirâmides - 05 - Egito - Alexania/GO', 'current_account': False}}]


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


while True:

    select = int(input(menu))

    if select == 4:

        new_client(client_list=client_list)

    if select == 5:
        new_account(client_list=client_list)

    if select == 11:
        print(client_list)
