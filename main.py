import json
import os

ARQUIVO = "conta.json"

def carregar_conta():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    return {"saldo": 0}

def salvar_conta(conta):
    with open(ARQUIVO, "w") as f:
        json.dump(conta, f, indent=4)

def ver_saldo():
    conta = carregar_conta()
    print(f"Seu saldo atual é: R${conta['saldo']:.2f}")

def depositar():
    valor = float(input("Valor do depósito: "))
    conta = carregar_conta()
    conta["saldo"] += valor
    salvar_conta(conta)
    print("Depósito realizado!")

def sacar():
    valor = float(input("Valor do saque: "))
    conta = carregar_conta()

    if valor <= conta["saldo"]:
        conta["saldo"] -= valor
        salvar_conta(conta)
        print("Saque realizado!")
    else:
        print("Saldo insuficiente!")

def menu():
    while True:
        print("\n=== Caixa Eletrônico ===")
        print("1 - Ver saldo")
        print("2 - Depósito")
        print("3 - Saque")
        print("4 - Sair")
        
        opc = input("Escolha: ")

        if opc == "1":
            ver_saldo()
        elif opc == "2":
            depositar()
        elif opc == "3":
            sacar()
        elif opc == "4":
            print("Finalizando...")
            break
        else:
            print("Opção inválida")

menu()
