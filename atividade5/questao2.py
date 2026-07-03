Entrada = ['PYTHON', 'java', 'JAVASCRIPT', 'C', 'RUBY']
saida = []

for i in range(0, len(Entrada)):
    if Entrada[i].isupper() == True and len(Entrada[i])>4:
        saida.append(Entrada[i])

print(saida)