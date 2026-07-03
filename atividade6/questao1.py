calcular_media = lambda x, y, z: (x+y+z)/3
valores = str(input("Digite 3 notas separadas por virgula: "))
valores = valores.split(',')
valores = tuple(valores)
notas = []
for num in valores:
    notas.append(int(num))
print(calcular_media(notas[0], notas[1], notas[2]))