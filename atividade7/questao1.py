import csv

with open('alunos.csv', 'w', newline='') as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(['Aluno', 'Nota'])
    quant = int(input('Quantidade de alunos: '))
    for i in range(quant):
        nome_produto = str(input('Nome do aluno: '))
        preco_produto = float(input('Nota do aluno: '))
        writer.writerow([nome_produto, preco_produto])

soma = 0
with open('alunos.csv', 'r') as arquivo:
    reader = csv.reader(arquivo)
    next(reader)
    for linha in reader:
        preco = float(linha[1])
        soma += preco

media = soma/quant
print(media)