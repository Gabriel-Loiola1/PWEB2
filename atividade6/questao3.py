def Calculadora(num1, num2, operacao):
    num1 = int(num1)
    num2 = int(num2)
    if(operacao == 'soma'): return num1 + num2

    if(operacao == 'subtracao'): return num1 - num2

    if(operacao == 'multiplicacao'): return num1 * num2

    if(operacao == 'divisao'): return num1/num2

operacao = str(input('Digite: num1, num2, operacao: '))
operacao = operacao.split(',')
print(Calculadora(*operacao))