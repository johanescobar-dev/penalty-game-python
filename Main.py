import random

goles = 0
intento = 0

while intento < 3:
    print("\nIntento número:", intento + 1)
    print("Elige dónde patear el penal:")
    print("1. Izquierda")
    print("2. Centro")
    print("3. Derecha")

    eleccion = 0
    while eleccion not in [1, 2, 3]:
        try:
            eleccion = int(input("Elige (1, 2 o 3): "))
        except ValueError:
            print("Entrada inválida, escribe un número.")

    portero = random.randint(1, 3)

    if eleccion == portero:
        print("¡El portero la atajó!")
    else:
        print("¡Metiste goooool!")
        goles += 1

    intento += 1

print("\nIntentos terminados.")
print("Goles anotados:", goles)

if goles == 3:
    print("¡Eres el mejor!")
    print("🔥 Perfecto, no fallaste ningún penal 🔥")
elif goles == 2:
    print("¡Eres un buen tirador!")
elif goles == 1:
    print("¡Eres muy malo!")
else:
    print("No metiste ningún gol.")