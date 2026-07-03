import random

numero = random.randint(1,100)
binario = bin(numero)[2:]
print('Gerado: ',binario)
print('Decimal: ',numero)