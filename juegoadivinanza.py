import random

numero_secreto = random.randint(1,100)
cant_intentos = 0
max_intentos = 5
adivinado = False
msj_perdiste = "Perdiste!! el número era {}"
print("Bienvenido a \"Adivina el Numero\", Comencemos! ")
while not adivinado:
    if not cant_intentos < max_intentos:
        print(msj_perdiste.format(numero_secreto))
        break
    
    entrada = input("Introduce un número del 1 al 99:  ")
    numero=int(entrada)
    
    if numero == numero_secreto:
        print("Ganaste, ese era el número secreto!")
        adivinado = True
    elif numero < numero_secreto:
        if numero+25 < numero_secreto:
            print("El numero es mucho mayor al que ingresaste...")
        else:
            print("El numero es mayor al que ingresaste...")
    else:
        if numero-25 > numero_secreto:
            print("El numero es mucho menor al que ingresaste...")
        else:
            print("El numero es menor al que ingresaste...")
        
    cant_intentos += 1

print("Juego Finalizado")