def Estatistica(*args):
    soma = sum(args)
    media = soma / len(args)
    maximo = max(args)
    minimo = min(args)

    dicionario = {
        'soma': soma,
        'media': media,
        'maximo': maximo,
        'minimo': minimo
    }
    return dicionario

notas = str(input("Digite os valores(separadas por virgula): "))
valores = []
notas = notas.split(',')
for num in notas:
    valores.append(int(num))
valores = tuple(valores)
print(Estatistica(*valores))