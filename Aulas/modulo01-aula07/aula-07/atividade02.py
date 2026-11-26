META = 1000
META_MIN = 700
NUM_VENDEDOR = 10

total_vendedor = []
media_vendedor = []
meta_vendedor = []

for i in range(1, NUM_VENDEDOR +1):
    print(f"Vendedor {i}")
    qnt_vendas = int(input("Qual a quantidade de vendas? "))
    venda_vendedor = []

    for n in range(1, qnt_vendas +1):
        valor = float(input("Qual o valor da venda? "))
        venda_vendedor.append(valor)

    total = sum(venda_vendedor)
    media = total / qnt_vendas

    if total >= META:
        meta = "Meta Batida!"
    elif total >= META_MIN:
        meta = "Meta Mínima Batida!"
    else:
        meta = "Meta não batida..."

    total_vendedor.append(total)
    media_vendedor.append(media)
    meta_vendedor.append(meta)

    print(f"\nVendedor {i} ")
    print(f"Total: R${total_vendedor}")
    print(f"Média: R${media_vendedor}")
    print(f"Meta: R${meta_vendedor}")