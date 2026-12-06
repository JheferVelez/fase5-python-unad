# ==============================================================================
# Nombre del estudiante: Jhefer Leandro Silva Velez
# Identificación (CC): 1000163942
# Grupo: 213022_894
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código: 213022) - Fase 5 Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# Código fuente: Autoría propia
# ==============================================================================

# Matriz inicial de sesiones de clientes en la plataforma digital
# Formato de cada fila: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
SESIONES_CLIENTES = [
    ["CLI-001", 240, 12],  # Duración > 180 y Clics > 8 -> Alto
    ["CLI-002", 45, 5],    # Duración < 60 -> Bajo
    ["CLI-003", 150, 2],   # Clics < 3 -> Bajo
    ["CLI-004", 180, 9],   # Límite exacto: Duración == 180 (no > 180) -> Medio
    ["CLI-005", 210, 6],   # Duración > 180, pero Clics <= 8 -> Medio
    ["CLI-006", 320, 15],  # Duración > 180 y Clics > 8 -> Alto
    ["CLI-007", 60, 3],    # Límite exacto: Duración == 60 y Clics == 3 -> Medio
]


def clasificar_compromiso(duracion_segundos, numero_clics):
    """
    Calcula la clasificación de compromiso de una sesión a partir de su
    duración en segundos y el número de clics realizados.

    Reglas de negocio:
        - "Alto": Duración > 180 segundos Y Clics > 8.
        - "Bajo": Duración < 60 segundos O Clics < 3.
        - "Medio": En cualquier otro caso.

    Parámetros:
        duracion_segundos (int | float): Duración de la sesión en segundos.
        numero_clics (int): Cantidad de clics realizados durante la sesión.

    Retorna:
        str: Nivel de compromiso ("Alto", "Medio", "Bajo" o "Datos inválidos").
    """
    if duracion_segundos < 0 or numero_clics < 0:
        return "Datos inválidos"

    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
    """
    Recorre la matriz de sesiones de clientes mediante una estructura repetitiva,
    evalúa el nivel de compromiso de cada cliente e imprime un informe detallado
    y un resumen estadístico final.

    Parámetros:
        matriz_sesiones (list[list]): Matriz con filas [ID_Cliente, Duracion, Clics].
    """
    print("=" * 68)
    print("     INFORME DE COMPROMISO DE SESIONES - PLATAFORMA DIGITAL")
    print("=" * 68)

    if not matriz_sesiones:
        print("No hay sesiones registradas para evaluar.")
        return

    # Contadores para resumen estadístico
    conteo_alto = 0
    conteo_medio = 0
    conteo_bajo = 0

    print(f"{'ID Cliente':<14} | {'Duración (s)':>12} | {'Clics':>7} | {'Compromiso':<12}")
    print("-" * 68)

    # Estructura repetitiva para recorrer cada fila de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        if clasificacion == "Alto":
            conteo_alto += 1
        elif clasificacion == "Medio":
            conteo_medio += 1
        elif clasificacion == "Bajo":
            conteo_bajo += 1

        print(f"{id_cliente:<14} | {duracion:>12} | {clics:>7} | {clasificacion:<12}")

    print("-" * 68)
    print(f"Total de sesiones evaluadas : {len(matriz_sesiones)}")
    print(
        f"Resumen de clasificación    : "
        f"Alto = {conteo_alto} | Medio = {conteo_medio} | Bajo = {conteo_bajo}"
    )
    print("=" * 68)


def registrar_sesion_manual(matriz_sesiones):
    """
    Permite al usuario ingresar sesiones adicionales por teclado con validación
    de datos antes de generar el informe.
    """
    while True:
        opcion = input("\n¿Desea agregar una sesión adicional a la matriz? (s/n): ").strip().lower()
        if opcion == "n":
            break
        elif opcion == "s":
            id_cliente = input("Ingrese el ID del cliente (ej. CLI-008): ").strip().upper()
            while id_cliente == "":
                print("El ID del cliente no puede estar vacío.")
                id_cliente = input("Ingrese el ID del cliente (ej. CLI-008): ").strip().upper()

            try:
                duracion = int(input("Ingrese la duración de la sesión en segundos (>= 0): "))
                clics = int(input("Ingrese el número de clics (>= 0): "))
                if duracion < 0 or clics < 0:
                    print("Error: La duración y los clics deben ser mayores o iguales a 0.")
                    continue
                matriz_sesiones.append([id_cliente, duracion, clics])
                print(f"Sesión {id_cliente} agregada correctamente.")
            except ValueError:
                print("Error: Debe ingresar valores numéricos enteros.")
        else:
            print("Opción no válida. Escriba 's' para sí o 'n' para no.")


def main():
    """Función principal que coordina la ejecución del programa."""
    generar_informe_compromiso(SESIONES_CLIENTES)
    registrar_sesion_manual(SESIONES_CLIENTES)
    print("\n--- INFORME FINAL ACTUALIZADO ---")
    generar_informe_compromiso(SESIONES_CLIENTES)


if __name__ == "__main__":
    main()
