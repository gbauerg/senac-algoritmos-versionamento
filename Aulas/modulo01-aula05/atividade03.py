venda = float(input("Qual o valor da venda? "))

match venda:
    case i if i <= 99:
        print("Venda Pequena.")
    case i if 100 <= i <= 499:
        print("Venda Média.")
    case i if i > 500:
        print("Venda Grande.")
        