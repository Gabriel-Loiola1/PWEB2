from datetime import datetime, timedelta, time
import math

day = datetime.now()
data = day.strftime('%d/%m/%Y')
hora = day.strftime('%H:%M')

print('Hoje e: ', data, 'e agora sao: ', hora)


print("\n")


data_nascimento = input('Digite sua data de nascimento(dd/mm/aaaa): ')
data_nascimento = list(map(int, data_nascimento.split('/')))
data_nascimento = datetime(data_nascimento[2], data_nascimento[1], data_nascimento[0])

data_atual = datetime.now()

diferença = data_atual - data_nascimento
idade = diferença.days / 365

print(math.floor(idade))


print('\n')


hoje = datetime.now()
ontem = hoje - timedelta(days=1)
amanha = hoje + timedelta(days=1)
print('Ontem: ', ontem.strftime('%d/%m/%Y'))
print('Hoje: ', hoje.strftime('%d/%m/%Y'))
print('Amanha: ', amanha.strftime('%d/%m/%Y'))


print('\n')


data = '2025-05-10 14:30'
data = data.split(' ')[1]
data = datetime.strptime(data, '%H:%M').time
print(data)


print('\n')


ano = datetime.now()
ano = ano.year
natal = datetime(int(ano), 12, 25)
data_atual = datetime.now()
proximo_natal = natal - data_atual
print('Dias para o proximo natal: ', proximo_natal.days, 'dias!')