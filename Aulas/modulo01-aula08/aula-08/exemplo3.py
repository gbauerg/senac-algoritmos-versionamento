quantidade = int(input("Quantos livros serão registrados? "))
livros = []

for i in range(quantidade):
    print(f"\nLivro {i+1}")
    livro = {}
    livro["titulo"] = input("Qual o nome do livro? ")
    livro["autor"] = input("Quem é o autor do livro? ")
    livro["ano"] = int(input("Qual o ano de publicação desse livro? "))
    livro["genero"] = input("Qual o gênero do livro? ")
    livro["num_paginas"] = int(input("Qual o número de páginas dele? "))

    livros.append(livro)
    print(30*"=")

print("\nResultado:")

for elemento in livros:
    if elemento["ano"] >= 2020:
        print(elemento["titulo"])
        print(elemento["ano"])

