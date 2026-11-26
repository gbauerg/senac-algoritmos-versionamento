for i in range(3):
    valor = float(input("Qual o valor do produto? "))
    quant = float(input("Qual a quantidade de produtos vendidos? "))
    valor_final = valor * quant
    print(f"A venda deu um total de R${valor_final:.2f}.")
