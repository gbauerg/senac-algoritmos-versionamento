valor = float(input("Qual o valor da venda? "))

print('''
[1] - PIX: 12%
[2] - Débito: 8%
[3] - Crédito: 5%
[4] - Dinheiro: 15%
''')

escolha = int(input("Qual modo de pagamento você deseja usar?"))

match escolha:
    case 1: 
        desconto = valor*0.88
        valor_final = valor - desconto
    case 2: 
        desconto = valor*0.92
        valor_final = valor - desconto
    case 3: 
        desconto = valor*0.95
        valor_final = valor - desconto
    case 4: 
        desconto = valor*0.85
        valor_final = valor - desconto
    case _:
        print("Opção Inválida. Tente novamente.")

if escolha in [1,2,3,4]:
    print(f"Sua compra deu R${valor:.2f}. Com os R${valor_final:.2f} de desconto, ela ficou por R${desconto:.2f}.")
else:
    print("Escolha outra opção.")