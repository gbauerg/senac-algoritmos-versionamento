num = float(input("Digite um número: "))

match num:
    case i if i == 0:
        print("O número digitado é zero.")
    case i if i > 0: 
        print("O número digitado é positivo.")
    case i if i < 0:
        print("O número digitado é negativo.")