from datetime import datetime

dicionario = {
    'texto': '',
    'quant_palavras:': ''
}

dicionario['texto'] = input('Digite uma frase: ')
dicionario['quant_palavras:'] = len((dicionario['texto'].split()))
print(dicionario)



cont = 's'
contnotas = 's'
notas = 0
quantnotas = 0
alunos = {}

while cont == 's':
    contnotas = 's'
    nome = input('Nome do aluno: ')
    while contnotas == 's':
        notas += int(input('Nota do aluno: '))
        quantnotas+=1
        contnotas = input('Há mais notas?: ')
    notas = notas/quantnotas
    alunos.update({f'{nome}': notas})
    quantnotas=0
    notas=0
    cont = input('Há mais alunos?: ')

print(alunos)



cont = 's'
quant = 0
preco = 0
quantproduto = 0
carrinho = {}

while cont == 's':
    contnotas = 's'
    nome = input('Nome do produto: ')
    quantproduto = int(input('Quantidade: '))
    preco = float(input('Preco unitário: '))
    preco = quantproduto * preco
    quant += 1
    carrinho.update({f'Nome{quant}: ': nome, f'Quantidade{quant}: ': quantproduto, f'Preco{quant}: R$': preco})
    cont = input('Há mais produtos?: ')

print(carrinho)



cont = 's'
quant = 0
convidados = {}

while cont == 's':
    nome = input('Nome: ')
    if nome in convidados:
        convidados[nome] +=1
    else: convidados[nome] = 1
    cont = input('Há mais convidados?: ')

print(convidados)



pessoa = {}
data_nascimento = input('Digite sua data de nascimento(dd/mm/aaaa): ')
data_nascimento = list(map(int, data_nascimento.split('/')))
ano = data_nascimento[2]
data_nascimento = datetime(data_nascimento[2], data_nascimento[1], data_nascimento[0])

if datetime(ano, 3, 21) <= data_nascimento <= datetime(ano, 4, 20):
    signo = 'Áries'
elif datetime(ano, 4, 21) <= data_nascimento <= datetime(ano, 5, 20):
    signo = 'Touro'
elif datetime(ano, 5, 21) <= data_nascimento <= datetime(ano, 6, 20):
    signo = 'Gémeos'
elif datetime(ano, 6, 21) <= data_nascimento <= datetime(ano, 7, 22):
    signo = 'Câncer'
elif datetime(ano, 7, 23) <= data_nascimento <= datetime(ano, 8, 22):
    signo = 'Leão'
elif datetime(ano, 8, 23) <= data_nascimento <= datetime(ano, 9, 22):
    signo = 'Virgem'
elif datetime(ano, 9, 23) <= data_nascimento <= datetime(ano, 10, 22):
    signo = 'Libra'
elif datetime(ano, 10, 23) <= data_nascimento <= datetime(ano, 11, 21):
    signo = 'Escorpião'
elif datetime(ano, 11, 22) <= data_nascimento <= datetime(ano, 12, 21):
    signo = 'Sagitário'
elif datetime(ano, 12, 22) <= data_nascimento <= datetime(ano, 12, 31) or datetime(ano, 1, 1) <= data_nascimento <= datetime(ano, 1, 20):
    signo = 'Capricórnio'
elif datetime(ano, 1, 21) <= data_nascimento <= datetime(ano, 2, 19):
    signo = 'Aquário'
elif datetime(ano, 2, 20) <= data_nascimento <= datetime(ano, 3, 20):
    signo = 'Peixes'

pessoa['data'] = data_nascimento.strftime('%d/%m/%Y')
pessoa['signo'] = signo

print(pessoa)