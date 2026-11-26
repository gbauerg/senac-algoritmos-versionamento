# lista = [["a", "b", "c"] ,1 , 2]

produto = {
    "nome": "Notebook", 
    "preco": 1500,
    "marca": "Lenovo"
}

print(f"Marca: {produto['marca']}")
print(f"Dicionário Completo: {produto}")

print("\nAlterando o Dicionário")
produto["marca"] = "HP" #altera valor na chave
produto["tela"] = '17"' # criar chave
del produto["preco"] #apagar chave
print(f"Dicionário Completo: {produto}")

if produto["nome"] == "Notebook":
    print("Produto encontrado.")

