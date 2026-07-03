num = int(input("Informe o número a ser verificado: "))

if (num < 2):
    print(f"O número {num} não é primo!")
else:
    for cont in range(2, num):
        if (num % cont == 0):
            print(f"O número {num} não é primo!")
            break
    if(cont + 1 == num):
        print(f"O número {num} é primo!")