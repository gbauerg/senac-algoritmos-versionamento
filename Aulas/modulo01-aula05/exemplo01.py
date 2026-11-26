print('''
[1] - Marketing
[2] - Financeiro
[3 a 5] - Administração
[6 a 9] - TI
[10 a 20] - Serviços Gerais
''')

opcao = int(input("Informe a opção escolhida: "))

match opcao:
    case 1:
        print("Marketing")
    case 2:
        print("Financeiro")
    case 3|4|5:
        print("Adminstração")
    case 6|7|8|9:
        print("TI")
    case i if 10 <= i <= 20:
        print("Serviços Gerais")
    case _:
        print("Código Inválido.")