#o fluxo do programa que pergunte quantidade de produtos e preço individual
#funcao mostra valor total pago
quantidade_pessoas = int(input("Quantas pessoas compraram? "))
compras = {}

def compras_total(q, p):
    resultado = q*p
    print(f"Preço final: R${resultado:.2f}")


for i in range(quantidade_pessoas):
    print(f"\nComprador {i+1}")
    quantidade = compras["quantidade"] = int(input("Quantos produtos foram comprados? "))
    preco = compras["preco"] = float(input("Quanto foi cada produto? "))
    compras_total(quantidade, preco)