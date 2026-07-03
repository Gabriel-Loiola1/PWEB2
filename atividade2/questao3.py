from decimal import Decimal



numero = int(input("Informe o número: "))

raiz = Decimal(numero ** 0.5)

print(raiz.quantize(Decimal('0.0001')))