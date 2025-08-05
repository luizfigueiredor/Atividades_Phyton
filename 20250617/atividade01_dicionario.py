dicionario = {
    'cafe' : 'coffe',
    'maçã' : 'apple',
    'vermelho' : 'red',
    'azul' : 'blue',
    'arroz' : 'rice'
}
while True:
    palavra = input("Informe a palavra (escreva 'sair' para sair): ")
    if palavra == 'sair':
        break
    if palavra in dicionario:
        print(f"A palavra escolhida em inglês é: {dicionario[palavra]}")
    else:
        print(f"A palavra {palavra} não foi encontrada")
    
