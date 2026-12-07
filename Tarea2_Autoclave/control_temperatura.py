temperatura = 110.0
sistema_activo = True

# Límite de 20 ciclos
ciclos = 0
MAX_CICLOS = 20

# CICLO DE CONTROL
while sistema_activo and ciclos < MAX_CICLOS:
    ciclos += 1
    print(f"\nCiclo de muestreo: {ciclos}")

    # PARADA DE EMERGENCIA
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        print("Resistencia: APAGADA")
        print("Válvula de alivio: ABIERTA")
        print("Sistema detenido por seguridad.")
        sistema_activo = False

    # TEMPERATURA MENOR A 115 °C
    elif temperatura < 115:
        print("Estado: CALENTANDO")
        print("Resistencia: ENCENDIDA")
        print("Válvula de alivio: CERRADA")
        temperatura += 2

    # TEMPERATURA ENTRE 115 Y 121 °C
    elif temperatura <= 121:
        print("Estado: FASE ESTABLE DE ESTERILIZACIÓN")
        print("Resistencia: APAGADA")
        print("Válvula de alivio: CERRADA")

    # TEMPERATURA MAYOR A 121 °C
    else:
        print("Estado: ENFRIAMIENTO ACTIVO")
        print("Resistencia: APAGADA")
        print("Válvula de alivio: ABIERTA")
        temperatura -= 3

    print(f"Temperatura actual: {temperatura:.1f} °C")
    print("-" * 40)

if ciclos >= MAX_CICLOS and sistema_activo:
    print("\nSimulación Finalizada.")
    print(f"Se alcanzó el límite de {MAX_CICLOS} ciclos.")
