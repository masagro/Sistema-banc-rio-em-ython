# 🏦 Sistema Bancário em Python

Este projeto é um **Sistema Bancário simples**, desenvolvido para
praticar o uso de **funções em Python**, manipulação de dados, interação
via terminal e organização de código.\
O sistema simula operações bancárias básicas e funciona inteiramente no
console.

------------------------------------------------------------------------

## 🚀 Funcionalidades

### 🔹 1. Consultar Saldo

Exibe: - Saldo atual\
- Limite de crédito\
- Total disponível para saque

### 🔹 2. Depósito

Permite realizar depósitos diretamente na conta do cliente.

### 🔹 3. Saque

Realiza saques utilizando primeiro o saldo e, se necessário, o limite
disponível.\
Inclui verificação de saldo insuficiente.

### 🔹 4. Adicionar Novo Cliente

Registra um novo cliente coletando: - CPF\
- Nome\
- Data de nascimento\
- Endereço completo

### 🔹 5. Criar Conta Corrente

Habilita uma conta corrente para clientes já cadastrados, solicitando: -
Depósito inicial\
- Limite de crédito

------------------------------------------------------------------------

## 🧠 Estrutura de Armazenamento

Os clientes são armazenados em uma lista de dicionários (`client_list`),
onde cada CPF é a chave principal:

``` python
{
    12345678900: {
        "name": "Nome do Cliente",
        "birth_data": "00/00/0000",
        "full_address": "Endereço Completo",
        "current_account": True,
        "balance": 1200.0,
        "limit": 600.0
    }
}
```

------------------------------------------------------------------------

## 📂 Funções do Sistema

-   **menu_dos()** --- Exibe o menu principal.\
-   **new_client()** --- Adiciona um novo cliente ao sistema.\
-   **new_account()** --- Cria ou habilita a conta corrente do cliente.\
-   **bank_balance()** --- Consulta o saldo e informações financeiras.\
-   **bank_deposit()** --- Realiza depósitos.\
-   **bank_withdraw()** --- Realiza saques considerando saldo e limite.

------------------------------------------------------------------------

## 🖥 Como Executar o Programa

1.  Instale o **Python 3**.

2.  Salve o código em um arquivo, por exemplo:

        sistema_bancario.py

3.  Execute o programa pelo terminal:

    ``` bash
    python sistema_bancario.py
    ```

4.  Utilize o menu interativo para acessar as funcionalidades.

------------------------------------------------------------------------

## 🎯 Objetivo do Projeto

Este projeto foi criado com a intenção de praticar:

-   Criação e uso de funções\
-   Estruturação de dados com dicionários\
-   Processos lógicos de operações bancárias\
-   Interação com o usuário via terminal

------------------------------------------------------------------------

## 📘 Melhorias Futuras

Possíveis evoluções para o sistema:

-   Validação de CPF\
-   Persistência dos dados em arquivos (JSON, CSV ou banco de dados)\
-   Histórico de transações\
-   Interface gráfica com Tkinter ou versão web com Flask\
-   Refatoração para Programação Orientada a Objetos (POO)

------------------------------------------------------------------------

## 📄 Observação

Este projeto é **didático** e não deve ser utilizado como sistema
bancário real.
