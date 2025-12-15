# Avenida 1
#55 verde
#5 amarelo
#45 vermelho

# Avenida 2
#25 verde
#5 amarelo
#75 vermelho

#pedestre
#10 segundos verdes
#5 segundos amarelo
#90 segundos vermelho


#Devem existir dois semaforos vermelhos
#Um verde ou amarelo

#Apresentar a cada 5 segundos durante 420 segundos

cycle_time = 0

#cria um relógio de 5 em 5 segundos
for seconds in range (0, 421, 5):

    #Calcula onde está no ciclo de 105s
    cycle_time = seconds % 105

    #Sinalizando Semáforo da avenida 1
    if cycle_time < 55:
        av1 = "VERDE"
    elif cycle_time < 60:
            av1 = "AMARELO"
    else:
        av1 = "VERMELHO"

   #Sinalizando Semáforo da avenida 2
    if cycle_time < 60:
        av2 = "VERMELHO"
    elif cycle_time < 85:
        av2 = "VERDE"
    elif cycle_time < 90:
            av2 = "AMARELO"
    else:
        av2 = "VERMELHO"

    #Sinalizando Semáforo do pedestre
    if cycle_time < 90:
        ped = "VERMELHO"
    elif cycle_time < 100:
        ped = "VERDE"
    else:
        if seconds % 2 == 0:
            ped = "AMARELO"
        else:
            ped = "DESLIGADO"


    print(f"Tempo: {seconds} segundos")
    print(f"Avenida 1: {av1}")
    print(f"Avenida 2: {av2}")
    print(f"Pedestre: {ped}")
    print("-------------------------")

print("Simulacao finalizada com sucesso")

