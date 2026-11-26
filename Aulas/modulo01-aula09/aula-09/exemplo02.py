qnt_vendas = int(input("Quantas vendas foram feitas? "))
def calcula_venda(q, p):
    r = q*p
    print(f"O total dessa compra foi R${r:.2f}")

    
for i in range(qnt_vendas):
    print(f"\nVenda {i+1}")
    qnt = int(input("Quantidade: "))
    preco = float(input("Informe o preço: "))
    calcula_venda(qnt, preco)

print("\nPrograma Encerrado.")



