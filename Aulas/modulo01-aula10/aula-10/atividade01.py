try:
    saldo = 1000
    saque = float(input("\nQuanto deseja sacar? "))

except KeyboardInterrupt:
    print("\nPrograma finalizado pelo usuário")
    exit()

except (ValueError, TypeError):
    print("Digite apenas números.")

else:
    if saque > saldo:
        print(f"Saldo Insuficiente. Saldo atual: R$ {saldo}")

    elif saque < 2:
        print("O caixa não possui esse valor em notas.")
         
    else:
        saldo_restante = saldo - saque
        saldo = saldo_restante
        print(f"Você sacou R${saque}, restando R${saldo:.2f} em sua conta.")

finally:
    print("\nOperação Encerrada.")