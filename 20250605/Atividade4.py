print("Tabuada do 1 ao 10")
resultado = 0
for i in range(1,11):
    print(f"Tabuada do {i}")
    for j in range(1,11):
        resultado = i * j
        print(i, "x", j, "=", resultado)
        
