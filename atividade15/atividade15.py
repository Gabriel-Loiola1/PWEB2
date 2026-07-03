import random, math, json
from datetime import datetime

alunos = {
    '1': {
        'nome': 'Gabriel',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '2': {
        'nome': 'Rafael',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '3': {
        'nome': 'Fabricyo',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '4': {
        'nome': 'Carlos',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '5': {
        'nome': 'Maria',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '6': {
        'nome': 'Vini',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '7': {
        'nome': 'Felipe',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '8': {
        'nome': 'Bruno',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '9': {
        'nome': 'Ester',
        'nota': 0,
        'situacao': 'Pendente',
    },
    '10': {
        'nome': 'Antonio',
        'nota': 0,
        'situacao': 'Pendente',
    }
}

data_atual = datetime.now()
data = data_atual.strftime('%Y-%m-%d')

for id, aluno in alunos.items():
    notas_aleatorias = [random.uniform(4.0, 10.0) for cont in range(3)]

    aluno['nota'] = [round(nota, 1) for nota in notas_aleatorias]

    notas = aluno['nota']
    soma = math.fsum(notas)
    media = soma / len(notas)

    aluno['media'] = round(media, 2)

    aluno['data_avaliacao'] = data

    if(aluno['media'] >= 7):
        aluno['situacao'] = 'Aprovado'
    else:
        aluno['situacao'] = 'Reprovado'


alunos_json = json.dumps(alunos, indent=2)
print(f'{alunos_json}\n')