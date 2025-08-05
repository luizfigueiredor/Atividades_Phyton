pessoas = 0
temperatura_normal = 0
estado_febril = 0
febre = 0
febre_alta = 0
soma_pessoas = 0
soma_temperatura_normal = 0
soma_estado_febril = 0
soma_febre = 0
soma_febre_alta = 0
total_temperatura = 0
total_pessoas = 0
media_geral = 0
media_normal = 0
media_febril = 0
media_febre = 0
media_febre_alta = 0
normal = 0

while True:
        temperatura_normal = float(input("Informe a temperatura (Digite 0 para sair): "))
        if temperatura_normal == 0:
            print("Obrigado!")
            break
        total_temperatura = total_temperatura + temperatura_normal
        total_pessoas = total_pessoas + 1

        if temperatura_normal <= 37.2:
            normal += 1
            soma_temperatura_normal += temperatura_normal
            print("Temperatura Normal")
        elif temperatura_normal >= 37.3 and temperatura_normal <= 38:
            estado_febril += 1
            soma_estado_febril += temperatura_normal
            print("Estado Febril")
        elif temperatura_normal >= 38.1 and temperatura_normal <= 39:
            febre += 1
            soma_febre += temperatura_normal
            print("Você está com Febre")
        else:
            febre_alta += 1
            soma_febre_alta += temperatura_normal
            print("Você está com febre alta")

if total_temperatura > 0:
     media_geral = total_temperatura / total_pessoas
     media_normal = soma_temperatura_normal / normal if normal > 0 else 0
     media_febril = soma_estado_febril / estado_febril if estado_febril > 0 else 0
     media_febre = soma_febre / febre if febre > 0 else 0
     media_febre_alta = soma_febre_alta / febre_alta if febre_alta > 0 else 0

print("Resultados:")
print(f"Normal: {normal} pessoas - Média: {media_normal}°C")
print(f"Estado Febril: {estado_febril} pessoas - Média: {media_febril}°C")
print(f"Febre: {febre} pessoas - Média: {media_febre}°C")
print(f"Febre Alta: {febre_alta} pessoas - Média: {media_febre_alta}°C")
print(f"Média Geral: {total_pessoas} pessoas - Média: {media_geral}°C")
