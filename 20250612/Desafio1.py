lista = []
impar = []
par = []
multiplicação = 1
while True:
    num = int(input("Digite algum número (ou 0 para sair): "))
    if num ==0:
        break
    lista.append(num)
lista.sort()
print(lista)
soma=sum(lista)
print(soma)
for i in lista:
    if i %2==0:
        par.append(i)
        par.sort()
        print("Esses são os números pares {}".format(par))
    else:
        impar.append(i)
        impar.sort()
        print("Esses são os números ímpares {}".format(impar))