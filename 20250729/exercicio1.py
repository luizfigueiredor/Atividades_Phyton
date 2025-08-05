nome_do_arquivo="20250729\\nomes.txt"

nome = []
for i in range(3):
    nomes = input(f"Escreva o {i + 1}° nome: ")
    nome.append(nomes)


with open("20250729\\nomes.txt", "w",) as arquivo:
    for nomes in nome:
        arquivo.write(nomes + "\n")

print("Nomes gravados!")

         