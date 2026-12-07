
# PROCESAMIENTO OPTIMIZADO DE ALERTAS POR SOBRECORRIENTE

# Historial de lecturas de corriente de la subestación.
historial_lecturas = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000

# Convertir la lista en un conjunto para optimizar las búsquedas.
lecturas_registradas = set(historial_lecturas)


def buscar_valor_critico(valor):
    """
    Verifica si una lectura existe en el historial
    y genera una alerta si supera el límite permitido.
    """
    existe = valor in lecturas_registradas

    if existe and valor > 25.0:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA "
            "EN LA SUBESTACIÓN: EL VALOR SUPERA LOS LÍMITES"
        )

    return existe


# Prueba funcional del programa.
resultado = buscar_valor_critico(30.2)

print("Lectura encontrada:", resultado)
