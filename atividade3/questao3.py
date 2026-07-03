texto = str(input("Informe o texto: "))

cont = 0
vogais = ['a','e','i','o','u','E','I','O','U']
vogal = ''
for cont in texto:
    if cont in vogais:
        vogal = texto.find(cont)
        texto = texto.replace(vogais[vogal], 'A')
print(texto)