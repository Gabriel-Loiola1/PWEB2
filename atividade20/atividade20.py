class Tarefa:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao

    def __str__(self):
        return(f'Título: {self.titulo}\nDescrição: {self.descricao}')

class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, _titulo, _descricao):
        tarefa = Tarefa(_titulo, _descricao)
        self.tarefas.append(tarefa)

    def listar_tarefas(self):
        for tarefa in self.tarefas:
            print(tarefa, end='\n')

def Menu():
    gerenciador = GerenciadorTarefas()
    opcao = -1
    while opcao != 0:
        print("0 - Sair")
        print("1 - Adicionar tarefa")
        print("2 - Listar todas as tarefas")
        opcao = int(input('Opção: '))
        if opcao == 1:
            titulo = input('Título: ')
            descricao = input('Descrição: ')
            gerenciador.adicionar_tarefa(titulo, descricao)
        elif opcao == 2:
            gerenciador.listar_tarefas()

Menu()