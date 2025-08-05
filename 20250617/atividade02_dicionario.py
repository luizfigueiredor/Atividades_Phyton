frutas = {}
print("Cadastre a fruta desejada")
for i in range(3):
        nome = input(f"Digite o nome da fruta desejada:{i+1}° ")
        valor = float(input(f"Digite po preço que você deseja colocar por quilo '{nome}': R$ "))
        frutas[nome] = valor

        print("Aqui está o preço do quilo de suas frutas cadastradas:")
        for fruta, valor in frutas.items():
                print(f"{fruta.title()}: R$ {valor} por kg")