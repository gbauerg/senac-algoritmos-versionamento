valor_ingresso = float(input("Qual o valor do ingresso? "))

print('''
[1] - Inteira (sem desconto)
[2] - Meia entrada (50% de desconto); 
[3] - Promoção (30% de desconto). 
''')

opcao = int(input("Qual opção de ingresso deseja? "))

match opcao:
    case 1 :
        valor_final = valor_ingresso
        print(f"O valor a ser pago é R${valor_final:.2f}")
    case 2 :
        valor_final = valor_ingresso*0.5
        print(f"O valor a ser pago é R${valor_final:.2f}")
    case 3 :
        valor_final = valor_ingresso*0.7
        print(f"O valor a ser pago é R${valor_final:.2f}")
    case _:
        print("Opção de escolha inválida, selecione novamente.")