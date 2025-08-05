import random
nomes = []
sorteados = []
print("Digite os nomes(Digite 0 pra sair): ")
while True:
    nome=input("nome:")
    if nome.lower() == '0':
        break
    nomes.append(nome)
while nomes:
    sorteado = random.choice(nomes)
    sorteados.append(sorteado)
    nomes.remove(sorteado)
print("Ordem do sorteio:")
for i, nome in enumerate(sorteados, start=1):
    print(f"{i}º - {nome}")
alfabetica = sorted (sorteados)
print("Lista de nomes em ordem alfabética:")
for nome in alfabetica:
    print(nome)

