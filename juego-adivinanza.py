

import random


numero_secreto = random.randint(1,51)
adivinado = False
cantIntentos = 0
cantMaxIntentos = 5

print("Bienvenido al juego de Adivinar un número secreto")

while not adivinado:
    if not cantIntentos < cantMaxIntentos:
        print("¡Game Over! se terminaron tus 5 intentos! Vuelve a intentarlo!")
        break

    #entada = input("introduce un número del 1 al 50") -> Convertir a numero:
    #numero = int.(entrada)
    entrada = int(input("introduce un número del 1 al 50: "))

    if entrada == numero_secreto:
        print("¡Felicitaciones!! Has adivinado!!")
        adivinado = True    #Asi sale del bucle
    elif entrada < numero_secreto:
        print("Te quedaste corto, prueba uno mayor.....")
    else:
        print("Te pasaste, prueba otro menor...")
    
    cantIntentos += 1

