import random, math
from datetime import datetime

tarefas = [
    "Ler um capítulo de livro",
    "Fazer exercício físico",
    "Estudar um novo tópico",
    "Cozinhar uma refeição",
    "Meditar por 30 minutos",
    "Organizar a casa",
    "Assistir a um documentário",
    "Brincar com o cachorro",
    "Organizar guarda-roupas"
]


for dia in range(1,8):
    num_tarefas_dia = random.randint(1, 3)
    print(f'{num_tarefas_dia} tarefas a fazer hoje.')
    
    for tarefa in range(num_tarefas_dia):
        
        tarefa_atual = random.choice(tarefas)

        print(f'Iniciando a Tarefa : "{tarefa_atual}"')

        inicio = datetime.now()

        finalizar = input('Aperte Enter para finalizar a tarefa.')

        if(finalizar):
            fim = datetime.now()
            duracao = fim - inicio

            minutos = duracao.total_seconds() // 60

            print(duracao)

        


