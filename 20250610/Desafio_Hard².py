numero = int(input("Qual número você quer treinar a tabuada?: "))
acertos = 0
erros = 0

for i in range(1,11):
    resposta = int(input(f"{numero} X {i} = "))
    resultado_certo = numero * i 
    if resposta == resultado_certo:
      print("Resultado Correto")
      acertos += 1
    else:
      print(f"Resultado incorreto, o valor do resultado correto é {resultado_certo}")
    erros += 1
    
print(f"Total de acertos: {acertos}")
print(f"Total de erros: {erros}")
