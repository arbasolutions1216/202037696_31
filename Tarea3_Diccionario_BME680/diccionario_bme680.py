
# ESCENARIO 1: SENSOR DE CALIDAD DE AIRE INDUSTRIAL BME680
# ACTIVIDAD: DICCIONARIOS ANIDADOS EN PYTHON
# Protocolo de comunicacion: I2C

# FASE 1 Y 2: MAPA DE REGISTROS CORREGIDO
# Cada direccion contiene un diccionario con tres propiedades.
# Se elimina la clave duplicada y se corrige la anidacion.

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}


# FASE 3: MOSTRAR EL MAPA COMPLETO DE REGISTROS

print(" MAPA DE REGISTROS DEL SENSOR BME680")

for direccion, registro in mapa_bme680.items():
    print(f"\nDireccion: {direccion}")
    print(f"Estado: {registro['status']}")
    print(f"Calibracion: {registro['calib_val']}")
    print(f"Limite: {registro['limit']}")

print("\nTotal de registros:", len(mapa_bme680))


# FASE 4: CONSULTAS DINAMICAS CONTROLADAS

MAX_CONSULTAS = 3
consultas = 0

print("\nCONSULTA DINAMICA DE REGISTROS")

print("Direcciones disponibles: 0x60, 0x61 y 0x62")
print("Puede escribir salir para finalizar.")

while consultas < MAX_CONSULTAS:

    direccion = input(
        f"\nConsulta {consultas + 1}/{MAX_CONSULTAS}. "
        "Ingrese la direccion: "
    ).strip().lower()

    # Permitir que el usuario termine antes de los tres intentos.
    if direccion == "salir":
        print("Consulta finalizada por el usuario.")
        break

    # Cada entrada cuenta como un intento de consulta.
    consultas += 1

    # Acceso seguro al diccionario principal.
    registro = mapa_bme680.get(direccion)

    if registro is not None:

        print("\nRegistro encontrado correctamente.")
        print(f"Direccion: {direccion}")
        print(f"Estado: {registro.get('status', 'No definido')}")
        print(f"Calibracion: {registro.get('calib_val', 'No definido')}")
        print(f"Limite: {registro.get('limit', 'No definido')}")

        # Interpretacion del estado almacenado.
        if registro.get("status") is True:
            print("Interpretacion: registro habilitado.")
        else:
            print("Interpretacion: registro deshabilitado.")

    else:
        print("Error: la direccion no existe en el mapa.")
        print("Use una direccion valida: 0x60, 0x61 o 0x62.")

    print(f"Consultas realizadas: {consultas}/{MAX_CONSULTAS}")


print(" PROGRAMA FINALIZADO")
