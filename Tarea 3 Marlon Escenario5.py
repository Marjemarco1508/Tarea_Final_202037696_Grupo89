# ESCENARIO 5: Script de Consulta Dinámica y Segura - Módulo Phocos MPPT
# Autor: Leonardo

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

def consultar_registro():
    print("=== SISTEMA DE CONSULTA DE REGISTROS MPPT PHOCOS ===")
    max_intentos = 3
    intentos = 0
    
    while intentos < max_intentos:
        print(f"\n[Intento {intentos + 1} de {max_intentos}]")
        direccion = input("Ingrese la dirección hexadecimal del registro (ej. 0x10, 0x11, 0x15): ").strip()
        
        # Búsqueda segura utilizando el método .get()
        registro = mppt_phocos.get(direccion)
        
        if registro:
            print("\n[ÉXITO] ¡Registro encontrado en la memoria del dispositivo!")
            print(f"Dirección de Memoria: {direccion}")
            print(f"  - Origen de Hardware (hardware_source): {registro.get('hardware_source')}")
            print(f"  - Límite Técnico Seguro (max_safe_value): {registro.get('max_safe_value')}")
            print(f"  - Bandera de Sistema (system_flag): {registro.get('system_flag')}")
            break
        else:
            intentos += 1
            print(f"\n[ERROR CONTROLADO] La dirección '{direccion}' no existe en el mapa de memoria.")
            if intentos < max_intentos:
                print("Verifique la dirección hexadecimal e intente nuevamente.")
            else:
                print("\n[BLOQUEO DE SEGURIDAD] Se ha alcanzado el límite máximo de intentos permitidos. Saliendo del sistema...")

if __name__ == "__main__":
    consultar_registro()