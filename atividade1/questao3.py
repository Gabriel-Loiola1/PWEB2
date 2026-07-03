num = input("Informe o número a ser verificado: ")

arr = []
calc = 0

for digito in num:
    arr.append(int(digito))

for digito in arr:
    calc += digito ** 2

print(f"A soma dos quadrados do número {num} é igual a: {calc}")
