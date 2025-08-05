while True:
    usuario = str(input("Digite seu nome de usuário: "))
    senha = str(input("Digite a senha de usuário: "))
    if usuario == senha:
        print("A sua senha não pode ser igual ao seu nome de usuário, tente de novo")
    else:
        print("Cadastrado com sucesso!")
        break
    