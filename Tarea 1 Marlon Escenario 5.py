"""Módulo de validación de condiciones de seguridad en mantenimiento."""


def validar_seguridad(compuerta_cerrada, motor_detenido):
    """Valida que la compuerta esté cerrada y el motor detenido."""
    if compuerta_cerrada and motor_detenido:
        print(
            "Condición segura: Sistema autorizado para mantenimiento."
        )


if __name__ == "__main__":
    validar_seguridad(True, True)