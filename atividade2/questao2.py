for num in range(2, 30):
    for cont in range(2, num):
        if (num % cont == 0):
            break
    else:
        print(f"{num}")
