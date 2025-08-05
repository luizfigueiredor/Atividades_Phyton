contato = {}
while True:

    nome = input("Escreva o nome que você quer adicionar no dicionário de contatos ( escreva 'fim' para fechar): ")
    if nome == 'fim':
        break
    telefone = input(f"Digite o número de telefone para adicionar no dicionário de contatos {nome}:   ")
    email = input(f"Digite o email para adicionar no dicionario de contatos {nome}: ")
    contato[nome] = {
        'telefone' : telefone,
        'email' : email
        }
    
for nome, info in contato.items():
    print (f"Nome: {nome} | Telefone: {info['telefone']} | Email: {info['email']}")