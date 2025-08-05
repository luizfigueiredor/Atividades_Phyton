#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open("20250729\\nomes.txt", "r")as arquivo_origem:
    #Lendo o conteúdo do arquivo
    conteudo = arquivo_origem.read()


with open("20250729\\copia.txt", "w")as arquivo_destino:
#ESCREVENDO NO ARQUIVO
    arquivo_destino.write(conteudo)
print("Copiado com Sucesso")