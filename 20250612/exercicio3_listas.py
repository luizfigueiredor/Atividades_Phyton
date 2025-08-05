lista = []
lista2=[]
lista3=[]
while True:
    num = int(input("Digite alguns numeros (0 para sair): "))
    if num == 0:
        break
    lista.append(num)
lista.sort()
print(lista)
for j in lista:
    if lista.count(j) >1:
        lista2.append(j)
    else:
        lista3.append(j)
lista2.sort()
print(f"Números repetidos {lista2}")
lista3.sort()
print(f"Números que não são repetidos {lista3}")