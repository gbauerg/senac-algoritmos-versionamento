def compra(n,v):
    preco = n*v
    print(f"Preço Total: {preco}")


valor = float(input("Qual o valor do item? "))
quantidade = int(input("Quantos itens foram vendidos? "))
compra(valor, quantidade)

