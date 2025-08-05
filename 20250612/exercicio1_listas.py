nv = []
soma = 0
while True:
    numero = int(input("Digite um número (digite 0 para sair): "))
    if numero == 0:
        break
    nv.append(numero)
#Verifica a lista
if nv:
    soma = sum(nv)
    mutiplicacao = 1 
    for n in nv:
        mutiplicacao *= n
    maior = max(nv)
    menor = min(nv)
    print(f"Soma dos Números: {soma}")
    print(f"Mutiplicação dos Números: {mutiplicacao}")
    print(f"Maior Número: {maior}")
    print(f"Menor Número: {menor}")
else:
    print("Nenhum número foi informado")