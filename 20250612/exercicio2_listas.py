palavra = []
while True:
    letra = input("Digite uma palavra (digite 0 para sair): ")
    if letra == '0':
        break
    palavra.append (letra)
    print(palavra)
t = input("Qual das palavras você deseja contar quantas vezes aparece: ")
quantas = palavra.count(t)
print(f"essa palavra aparece {quantas} vezes")