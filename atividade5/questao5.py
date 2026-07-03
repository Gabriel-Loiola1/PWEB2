num=int(input("Digite um numero: "))
u=1
i=1
for i in range(1, num+1):
    for u in range(1, i+1):
        print(u, end='')
    print('')
for i in range(num, 0, -1):
    for u in range(1, i+1):
        print(u, end='')
    print()