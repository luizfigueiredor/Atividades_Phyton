frase = str(input("Digite uma frase: "))
vogal = ("a","e","i","o","u")
numero_de_vogal = 0
for letra in frase:
    if letra in vogal:
        numero_de_vogal = numero_de_vogal + 1
print("Sua frase tem {} vogais ".format(numero_de_vogal))