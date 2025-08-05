idademediahomens=0
idademediamulheres=0
idademediagrupo=0
idadehomem=0
idademulher=0
conthomem=0
contmulher=0

for i in range (5):
    idade= int(input("digite a idade da pessoa:"))
    sexo= input ("digite o sexo F/M: ")
    if sexo.upper() == "M":
        idadehomem+=idade
        conthomem+=1
    elif sexo.upper() == "F":
        idademulher+= idade
        contmulher+=1

idademediamulheres= idademulher/contmulher
idademediahomens=idadehomem/conthomem
idademediagrupo=(idadehomem+idademulher)/(conthomem+contmulher)
print(f"Idade média das mulheres {idademediamulheres:2f}")
print (f"Idade média dos homens {idademediahomens:2f}")
print(f"Idade média do grupo{idademediagrupo:2f}")