nome = str(input("Digite seu Nome: "))
idade = int(input("Quantos anos você tem?: "))
cnh = str(input("você possui CNH? (True/False): "))
veiculo = str(input("Você tem algum veículo (True/False): "))
if idade >= 18:
  if cnh == "True":
    if veiculo == "True":
     print("Pode dirigir")
    else:
     print("Precisa de um veículo") 
  else:
     print("Precisa tirar habilitação")    
else:
    print("Muito jovem para dirigir")