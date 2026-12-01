# Matriz de sesiones: [id_cliente, duracion_segundos, numero_clics]
SESIONES_CLIENTES = [
    ["CLI-001", 240, 12],   # Alto (duracion > 180 y clics > 8)
    ["CLI-002", 45, 5],     # Bajo (duracion < 60)
    ["CLI-003", 120, 2],    # Bajo (clics < 3)
    ["CLI-004", 150, 6],    # Medio
    ["CLI-005", 200, 7],    # Medio (duracion > 180, pero clics <= 8)
    ["CLI-006", 70, 4],     # Medio
]


def clasificar_compromiso(duracion_segundos, numero_clics):
    """Calcula el nivel de compromiso de una sesion segun duracion y clics."""
    if duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    return "Medio"


def generar_informe(sesiones):
    """Muestra el informe con el ID del cliente, duracion y clasificacion final."""
    print("\n--- INFORME DE COMPROMISO DE SESIONES ---")
    for id_cliente, duracion, clics in sesiones:
        clasificacion = clasificar_compromiso(duracion, clics)
        print(
            f"ID Cliente: {id_cliente} | "
            f"Duracion: {duracion} s | "
            f"Compromiso: {clasificacion}"
        )


if __name__ == "__main__":
    generar_informe(SESIONES_CLIENTES)
    input("\nPresiona Enter para salir...")
