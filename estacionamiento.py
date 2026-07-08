# --- CONFIGURACIÓN GLOBAL ---
CAPACIDAD_MAXIMA = 20
PRECIO_POR_HORA = 500.0

# --- CONTADORES Y ACUMULADORES GLOBALES ---
# Estos nos permitirán llevar las estadísticas del sistema
vehiculos_estacionados = []  # Lista para controlar la ocupación actual
total_vehiculos_atendidos = 0  # Contador
recaudacion_total = 0.0        # Acumulador
tiempo_total_estacionado = 0   # Acumulador

def mostrar_menu():
    """Imprime las opciones disponibles en la consola."""
    print("\n" + "="*35)
    print("   SISTEMA DE ESTACIONAMIENTO")
    print("="*35)
    print("1. Ingresar vehículo")
    print("2. Egresar vehículo y cobrar")
    print("3. Consultar disponibilidad")
    print("4. Ver estadísticas de la jornada")
    print("5. Salir del sistema")
    print("="*35)

def ingresar_vehiculo():
    """Maneja la lógica de ingreso de un nuevo vehículo."""
    # Validación: control de espacios disponibles
    if len(vehiculos_estacionados) >= CAPACIDAD_MAXIMA:
        print(">> ERROR: El estacionamiento está lleno. No hay lugares disponibles.")
        return

    patente = input("Ingrese la patente del vehículo: ").upper().strip()

    # Validaciones básicas de la patente
    if patente == "":
        print(">> ERROR: La patente no puede estar vacía.")
        return
    
    if patente in vehiculos_estacionados:
        print(f">> ERROR: El vehículo con patente {patente} ya está registrado adentro.")
        return

    # Ingreso exitoso
    vehiculos_estacionados.append(patente)
    print(f">> ÉXITO: Vehículo {patente} ingresado correctamente.")

def egresar_vehiculo():
    """Maneja la lógica de egreso, cálculo de tiempo y cobro."""
    global total_vehiculos_atendidos, recaudacion_total, tiempo_total_estacionado

    if len(vehiculos_estacionados) == 0:
        print(">> INFO: No hay vehículos actualmente en el estacionamiento.")
        return

    patente = input("Ingrese la patente del vehículo que desea retirar: ").upper().strip()

    if patente not in vehiculos_estacionados:
        print(">> ERROR: El vehículo no está registrado en el estacionamiento.")
        return

    # Estructura repetitiva y manejo básico de errores para validar un entero
    while True:
        try:
            horas = int(input("Ingrese la cantidad de horas completas que permaneció: "))
            if horas <= 0:
                print(">> ERROR: El tiempo de permanencia debe ser de al menos 1 hora.")
                continue
            break # Si ingresa un entero válido y mayor a 0, sale del bucle
        except ValueError:
            print(">> ERROR: Debe ingresar un número entero válido (ej. 1, 2, 4).")

    # Cálculos
    monto_a_pagar = horas * PRECIO_POR_HORA

    # Actualización de estado, contadores y acumuladores
    vehiculos_estacionados.remove(patente)
    total_vehiculos_atendidos += 1
    recaudacion_total += monto_a_pagar
    tiempo_total_estacionado += horas

    # Ticket de salida
    print("\n" + "-"*25)
    print("      TICKET DE SALIDA")
    print("-"*25)
    print(f"Patente: {patente}")
    print(f"Tiempo:  {horas} horas")
    print(f"Total:   ${monto_a_pagar:.2f}")
    print("-"*25)

def mostrar_estadisticas():
    """Calcula y muestra las estadísticas generales de uso."""
    ocupacion_actual = len(vehiculos_estacionados)
    
    print("\n--- ESTADÍSTICAS DEL DÍA ---")
    print(f"Ocupación actual: {ocupacion_actual} de {CAPACIDAD_MAXIMA} espacios ocupados.")
    print(f"Vehículos atendidos (egresados): {total_vehiculos_atendidos}")
    print(f"Recaudación total: ${recaudacion_total:.2f}")
    
    # Validación para evitar división por cero
    if total_vehiculos_atendidos > 0:
        promedio_horas = tiempo_total_estacionado / total_vehiculos_atendidos
        print(f"Tiempo promedio de estadía: {promedio_horas:.1f} horas por vehículo.")
    else:
        print("Tiempo promedio de estadía: N/A (aún no hay egresos).")

def iniciar_sistema():
    """Función principal que actúa como el motor del menú."""
    # Estructura repetitiva principal
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        # Estructuras condicionales para el flujo del programa
        if opcion == "1":
            ingresar_vehiculo()
        elif opcion == "2":
            egresar_vehiculo()
        elif opcion == "3":
            espacios_disponibles = CAPACIDAD_MAXIMA - len(vehiculos_estacionados)
            print(f"\n>> INFO: Hay {espacios_disponibles} lugares disponibles en este momento.")
        elif opcion == "4":
            mostrar_estadisticas()
        elif opcion == "5":
            print("\nCerrando el sistema. ¡Hasta luego!")
            break # Rompe el bucle y finaliza
        else:
            print(">> ERROR: Opción no válida. Por favor, seleccione un número del 1 al 5.")

# Punto de entrada del script
if __name__ == "__main__":
    iniciar_sistema()
