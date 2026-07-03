def ContarPares(num):
    i = 0
    while i <= num :
        i+=2
        if i<num : print(i)

num = int(input('Digite um numero: '))
ContarPares(num)