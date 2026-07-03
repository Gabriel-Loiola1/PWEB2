num = int(input("Informe o número a ser verificado: "))

calc = 0

for divisor in range(1, num):
    if(num % divisor == 0):
        calc += divisor

if(num == calc):
    print(f"O número {num} é um número perfeito!")
else:
    print(f"O número {num} não é um número perfeito!")