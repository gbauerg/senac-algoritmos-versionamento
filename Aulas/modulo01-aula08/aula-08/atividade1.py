quantidade = int(input("Qual a quantidade de vendedores? "))
vendedores = []

for i in range(quantidade):
    print(f"\nVendedor {i+1}")
    vendedor = {}
    vendedor["nome"] = input('Qual o nome do vendedor? ')
    vendedor["regiao"] = input("Qual a região desse vendedor? ")
    vendedor["valor_vendas"] = float(input("Qual o valor total das vendas dele? "))
    vendedor["qnt_vendas"] = int(input("Quantas vendas foram feitas esse mês? "))

    vendedores.append(vendedor)
    print(40*"=")

print(f"\nVendedores que bateram a meta: ")
for elemento in vendedores:
    if elemento["valor_vendas"] >= 5000:
        print(f" O vendedor {elemento["nome"]} vendeu R${elemento["valor_vendas"]:.2f}.")
    