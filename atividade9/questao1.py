import random

sorteados = []
numeros_usuario = []
acertos = 0

while len(sorteados) < 6:
    sorteados.append(random.randint(1, 60))

for i in range(len(sorteados)):
    numeros_usuario.append(int(input('Digite um numero: ')))

for i in range(len(sorteados)):
    if numeros_usuario[i] in sorteados:
        acertos+=1

print("Sorteados:          ", sorteados)
print("Numeros do usuario:   ", numeros_usuario)
print('Acertos: ', acertos)