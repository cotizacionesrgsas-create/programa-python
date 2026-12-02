"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital.
Autor: Nelson Iván Castro Rodríguez
"""

# Matriz de datos: [ID del cliente, Duración de la sesión (segundos), Número de clics]
sesiones = [
    [101, 240, 12],
    [102, 45, 10],
    [103, 120, 5],
    [104, 300, 2],
    [105, 181, 9],
    [106, 180, 8],
    [107, 60, 3],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración (s) y el número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz):
    """Recorre la matriz, clasifica cada sesión e imprime el informe."""
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 40)

    total_alto = 0
    total_medio = 0
    total_bajo = 0

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{clasificacion:<12}")

        if clasificacion == "Alto":
            total_alto += 1
        elif clasificacion == "Medio":
            total_medio += 1
        else:
            total_bajo += 1

    print("-" * 40)
    print(f"Sesiones analizadas: {len(matriz)}")
    print(f"Alto: {total_alto} | Medio: {total_medio} | Bajo: {total_bajo}")


generar_informe(sesiones)
