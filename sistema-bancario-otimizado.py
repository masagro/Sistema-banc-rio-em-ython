menu = """"
[1] Saldo
[2] Deposito
[3] Saque
[4] Adicionar novo cliente
[5] Criar conta corrente

[0] Sair
"""
client_list = [   
    {89645213801: {'name': 'Ana', 'birth_data': '12/12/1986', 'full_address': 'Rua Faraó - 58 - Egito - Alexania/GO', 'current_account': True, 'number_account': 12345}},
    {58796321458: {'name': 'Bruno', 'birth_data': '01/01/1990', 'full_address': 'Rua Sol - 10 - Egito - Alexania/GO', 'current_account': False, 'number_account': 67890}},
    {12365478901: {'name': 'Carla', 'birth_data': '23/03/1985', 'full_address': 'Av. das Flores - 25 - Brasil - Brasília/DF', 'current_account': True, 'number_account': 10101}},
    {32178965402: {'name': 'Diego', 'birth_data': '15/07/1992', 'full_address': 'Rua Atlântida - 89 - Grécia - Atenas', 'current_account': True, 'number_account': 20202}},
    {95175345609: {'name': 'Eduarda', 'birth_data': '06/06/1988', 'full_address': 'Rua Pôr do Sol - 12 - Egito - Alexania/GO', 'current_account': False, 'number_account': 30303}},
    {78945612378: {'name': 'Felipe', 'birth_data': '27/11/1981', 'full_address': 'Av. Central - 90 - Brasil - Goiânia/GO', 'current_account': True, 'number_account': 40404}},
    {65498732100: {'name': 'Gabriela', 'birth_data': '05/05/1995', 'full_address': 'Rua Primavera - 33 - França - Paris', 'current_account': False, 'number_account': 50505}},
    {85214796333: {'name': 'Henrique', 'birth_data': '08/04/1980', 'full_address': 'Av. das Palmeiras - 75 - Brasil - Recife/PE', 'current_account': True, 'number_account': 60606}},
    {14725836911: {'name': 'Isabela', 'birth_data': '22/08/1993', 'full_address': 'Rua Verde - 14 - Egito - Alexania/GO', 'current_account': True, 'number_account': 70707}},
    {96385274122: {'name': 'João', 'birth_data': '10/12/1987', 'full_address': 'Rua das Oliveiras - 19 - Grécia - Atenas', 'current_account': False, 'number_account': 80808}},
    {25836914733: {'name': 'Karen', 'birth_data': '14/07/1991', 'full_address': 'Rua Rosa - 88 - Brasil - São Paulo/SP', 'current_account': True, 'number_account': 90909}},
    {74185296344: {'name': 'Lucas', 'birth_data': '30/10/1989', 'full_address': 'Av. Nilo - 47 - Egito - Alexania/GO', 'current_account': False, 'number_account': 11223}},
    {36925814755: {'name': 'Mariana', 'birth_data': '12/01/1997', 'full_address': 'Rua das Estrelas - 101 - França - Lyon', 'current_account': True, 'number_account': 22434}},
    {15935748666: {'name': 'Nicolas', 'birth_data': '05/02/2084', 'full_address': 'Rua Azul - 07 - Egito - Alexania/GO', 'current_account': False, 'number_account': 33545}},
    {75395185277: {'name': 'Olívia', 'birth_data': '09/11/1999', 'full_address': 'Av. Marítima - 56 - Brasil - Salvador/BA', 'current_account': True, 'number_account': 44656}},
    {98765432188: {'name': 'Paulo', 'birth_data': '17/12/1983', 'full_address': 'Rua das Pirâmides - 05 - Egito - Alexania/GO', 'current_account': True, 'number_account': 55767}}]

def new_client(*, client_list):

    #Coletar CPF e verificar se já esta cadastrado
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
        state_acronym = str(input('Sigla do estado da residencia do cliente: '))

        # tratamento do endereço
        full_address = str(public_place + " - " + str(number_house) + " - " + neighborhood + " - " + city + "/" + state_acronym)
        
        new_client_data = {cpf:{
                "name": name,
                "birth_data": birth_data,
                "full_address": full_address,
                "current_account": bool,
                "number_account": int,
                "balance": float,
                "limit": float,
            }}
                
        client_list.append(new_client_data) 
        return client_list




while True:

    select = int(input(menu))

    if select == 4:

        new_client(client_list=client_list)

    if select == 11:
        print(client_list)
        





