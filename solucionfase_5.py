# Proyectos-Python
"Solución al Problema 1 — Sesiones de clientes. Programa en Python que clasifica el nivel de compromiso de los clientes según la duración de sesión y el número de clics."
# Fase 5 - Evaluación Final POA
# Problema 1: Sesiones de clientes en plataforma digital

# Matriz con 5 sesiones de clientes
sesiones = [
    [101, 210, 10],
    [102, 45, 5],
    [103, 120, 4],
    [104, 200, 7],
    [105, 50, 2]
]

# Función módulo: clasifica el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Bucle repetitivo para generar el informe
print("======== INFORME DE COMPROMISO DE CLIENTES ========")
for registro in sesiones:
    id_cliente = registro[0]
    duracion_sesion = registro[1]
    cantidad_clics = registro[2]
    resultado = clasificar_compromiso(duracion_sesion, cantidad_clics)
    print(f"ID Cliente: {id_cliente} | Nivel de compromiso: {resultado}")
