soma= 0
maior=0
menor=99999
for i in range (1, 8):
        num = int(input("Digite 7 números sem ser igual: "))
        soma = soma + num
        media = soma / i
        if num > maior:
                maior = num
        if num < menor:
                menor = num
print("O número menor é {} o maior é {} e a media é {}".format(menor, maior, media))
    