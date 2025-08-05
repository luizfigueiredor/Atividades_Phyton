nome_do_arquivo="20250729\\alunos.txt"
while True :
    nomes = input("Escreva o nome: ").lower()
    if (nomes == "sair"): 
        break
    nota = float(input("Digite a nota do aluno: "))
    with open(nome_do_arquivo, "a") as arquivo:
         arquivo.write(f"{nomes}={nota}\n")

