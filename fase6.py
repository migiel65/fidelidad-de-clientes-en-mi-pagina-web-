
# Matriz con los datos de las sesiones
# [ID del Cliente, Duracion en segundos, Numero de clics]

sesiones = [
    [101, 200, 10],
    [102, 45, 5],
    [103, 120, 6],
    [104, 250, 4],
    [105, 50, 2]
]


# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe de resultados
print("======================================")
print("  INFORME DE COMPROMISO DE CLIENTES")
print("======================================")
print("ID CLIENTE       CLASIFICACION")
print("--------------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente}              {clasificacion}")

print("--------------------------------------")
print("Proceso finalizado.")

