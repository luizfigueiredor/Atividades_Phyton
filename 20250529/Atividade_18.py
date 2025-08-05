altura = int(input("Me informe a altura, em centímetros: "))
largura = int(input("Me informe a largura, em centímetros: "))
comprimento = int(input("Me informe o comprimentro, em centímetros: "))
consumo = int(input("Me informe o consumo médio diário em litros/dia: "))
volume = float(altura*largura*comprimento)
conversao = float(volume*0.001)
autonomia = float(conversao/consumo)
if autonomia < 2:
  print("Seu consumo é elevado")
elif autonomia >= 2 and autonomia <= 7:
  print("consumo moderado")
elif autonomia > 7:
  print("Consumo reduzido")