#exemplo 01
# preco = float(input("Preço: "))
# quantidade = int(input("Qual a quantidade: "))
# total = preco * quantidade

# print(f"Total: {total}")

#exemplo 02
try:

    preco = float(input("Preço: "))
    quantidade = int(input("Qual a quantidade: "))
    total = preco * quantidade

    print(f"Total: {total}")

except ValueError:
    print(f"\nErro: Informe apenas números. ")


try:
    total_vendido = float(input("Qual foi o valor das compras? "))
    qnt = int(input("Qual a quantidade vendida? "))
    media_vendedor = total_vendido / qnt
    print(media_vendedor)

except ValueError:
    print(f"\nErro: Informe apenas números.")

except ZeroDivisionError:
    print(f"Não é possivel dividir a quantidade por zero.")


for i in range(5):
    total_vendido = float(input("Qual foi o valor das compras? "))
    qnt = int(input("Qual a quantidade vendida? "))
    media_vendedor = total_vendido / qnt
    print(media_vendedor)


for i in range(5):
    try:
        total_vendido = float(input("Qual foi o valor das compras? "))
        qnt = int(input("Qual a quantidade vendida? "))
        media_vendedor = total_vendido / qnt
        print(media_vendedor)

    except (ValueError, TypeError):
        print(f"\nErro: Informe apenas números")

    except KeyboardInterrupt:
        print("Programa finalizado pelo usuário")
        exit() #saida do for 

    except ZeroDivisionError:
        print(f"Não é possivel dividir a quantidade por zero.")
        exit()