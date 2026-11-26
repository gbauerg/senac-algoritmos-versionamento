MEDIA = 7
NUM_ESTUDANTES = 15

notas = []
media = []
medias = []
situacao = []

for i in range(1, NUM_ESTUDANTES +1):
    print(f"\nEstudante {i}")
    nota1 = float(input("Qual a primeira nota? "))
    nota2 = float(input("Qual a segunda nota? "))
    nota3 = float(input("Qual a terceira nota? "))
    nota4 = float(input("Qual a quarta nota? "))

    notas = [nota1, nota2, nota3, nota4]
    media = sum(notas)/4

    medias.append(media)

for i, medias in range(NUM_ESTUDANTES):
    if medias[i] >= 7:
        situacao = "Aluno aprovado! Média:, {medias}"
    else:
        situacao = "Aluno reprovado!"

    print(f"\nAluno {i}")
    print(f"Notas: {notas}")
    print(f"Media: {media}")
    print(f"Situação: {situacao}")
