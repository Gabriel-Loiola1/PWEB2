prim = 0
seg = 1
print("0\n1")
for cont in range(1, 9):
    terc = prim + seg
    print(f"{terc}")
    prim = seg
    seg = terc
    