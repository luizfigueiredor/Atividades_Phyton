#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open("20250729\\nomes.txt", "r",)as arquivo:
    linhas = arquivo.readlines()
  
for i, nome in enumerate(linhas, start=1):
        print(f"{i}: {nome.strip()}")
         