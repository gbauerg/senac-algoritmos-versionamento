def calcula_preco(q, p):
    calc = q*p
    print(f"Valor Total: {calc}")


qnt = int(input("Quantidade: "))
preco = float(input("Informe o preço: "))

calcula_preco(qnt, preco)