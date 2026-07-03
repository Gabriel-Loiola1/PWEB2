dados = []

for cont in range(10):
    nome_aluno = str(input(f"Informe o nome do {cont+1}º aluno: "))
    nota_aluno = int(input(f"Informe a nota do {cont+1}º aluno: "))

    dados.append([nome_aluno, nota_aluno])

dados.sort(key=lambda x:x[1], reverse=True)
print(dados[0])