"""Escenario 5: Gestión de voltaje en banco de baterías."""


def monitorear_baterias(voltios=24.0, max_muestras=10):
    """Ejecuta el ciclo de monitoreo y protección del banco de baterías."""
    chequeo_baterias = True
    muestras = 0

    while chequeo_baterias and muestras < max_muestras:
        if voltios > 30:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        muestras += 1

    print("Fin del ciclo de monitoreo.")


if __name__ == "__main__":
    monitorear_baterias()