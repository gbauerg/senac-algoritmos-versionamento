for i in range(10):
    print(f"Aluno {i+1}")
    nota1 = float(input("Qual a primeira nota? "))
    nota2 = float(input("Qual a segunda nota? "))
    nota3 = float(input("Qual a terceira nota? "))
    nota4 = float(input("Qual a quarta nota? "))
    media = (nota1 + nota2 + nota3 + nota4)/4
    if media >=7:
        print(f"Estudante Aprovado! Média Final: {media}.")
    else:
        print(f"Estudante Reprovado! Média Final: {media}.")