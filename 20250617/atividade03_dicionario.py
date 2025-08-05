aluno = {}

for i in range(3):
        nome_do_aluno = input(f"Digite o nome do :{i+1}° aluno")
        nota_do_aluno= float(input(f"Digite a nota do aluno '{nome_do_aluno}': "))
        aluno[nome_do_aluno] = nome_do_aluno

        print("nota dos alunos: ")
        soma_das_notas = 0 
        for nome_do_aluno, nota_do_aluno in aluno.items():
                print(f"{nome_do_aluno} : {nota_do_aluno}")
                soma_das_notas += nota_do_aluno
                media=soma_das_notas/3
                print(f"a media da turma é: {media}")