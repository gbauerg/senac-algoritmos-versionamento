try:
    total_vendido = float(input("Qual foi o valor das compras? "))
    qnt = int(input("Qual a quantidade vendida? "))
    media_vendedor = total_vendido / qnt

except (ValueError, TypeError):
    print(f"\nErro: Informe apenas números")

except KeyboardInterrupt:
    print("Programa finalizado pelo usuário")
    exit() #saida do for 

except ZeroDivisionError:
    print(f"Não é possivel dividir a quantidade por zero.")
    exit()

else: #se nao der erro
    print(media_vendedor)

finally: 
    print("Operação Encerrada.")