lista_produtos = ["Notebook", "Mouse", "Teclado", "Monitor"]
print(f"Lista Inicial: {lista_produtos}")

lista_produtos[0] = "PC Desktop"

print(lista_produtos)

lista_produtos.append("WebCam")

print(lista_produtos)

lista_produtos.insert(3, "Fone")

print(lista_produtos)

lista_produtos.pop(1)

lista_produtos.clear()

print(lista_produtos)

del lista_produtos