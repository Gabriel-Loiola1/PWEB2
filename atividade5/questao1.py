entrada = [1,2,3,4,5,3,2,6,1]
quantidade = []
saida = []
i=0

while i < len(entrada)-1:
    quant = entrada.count(entrada[i])
    quantidade.append(quant)
    print("Valor: ", entrada[i], "Repeticao: ", quant)

    if(entrada[i] not in saida and quant > 1):
        saida.append(entrada[i])

    i+=1

print(saida)