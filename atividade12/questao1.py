import json

def Agendar():
    nome = input("Digite o nome do paciente: ")
    idade = input("Digite a idade do paciente: ")
    data = input("Digite a data do atendimento (dd/mm/aaaa): ")
    horario = input("Digite o horário do atendimento (hh:mm): ")
    paciente = {'Nome': nome, 'Idade': idade, 'Data': data, 'Horario': horario}

    with open('atendimentos.json', 'w') as arquivo:
        json.dump(paciente, arquivo)

def Mostrar():
    with open('atendimentos.json', 'r') as arquivo:
        dados = json.load(arquivo)
        print(json.dumps(dados))

opcao = 0
while opcao != 3:
    print("\n=== Sistema de Agendamento - Psicóloga ===")
    print("1. Agendar novo atendimento")
    print("2. Mostrar atendimentos agendados")
    print("3. Sair")
    opcao = int(input('Digite uma opção: '))
    if opcao == 1: Agendar()
    elif opcao == 2: Mostrar()