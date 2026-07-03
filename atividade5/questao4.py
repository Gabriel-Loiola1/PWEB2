Entrada = [(1, 2), (3, 4), (5, 6)]
saida = [list(tupla) for tupla in Entrada]
for i in range(0, len(saida)): saida[i][1]+=10
print(saida)