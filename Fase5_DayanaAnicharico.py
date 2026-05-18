# Estudiante: Dayana Anicharico
# Curso: Fundamentos de Programación
# Problema 5: Registro de Horas Laborales (Versión Interactiva)
# Grupo: 156

def procesar_jornadas(matriz_recursos):
    """
    Módulo que calcula el total de horas y clasifica la jornada.
    """
    UMBRAL_ESTANDAR = 40
    
    print("\n" + "="*65)
    print(f"{'Nombre del Recurso':<22} | {'Horas Semanales':<16} | {'Clasificación':<18}")
    print("="*65)
    
    for fila in matriz_recursos:
        nombre = fila[0]
        
        # Sumamos las horas acumuladas en los días de la semana (índices 1 al 5)
        total_horas = sum(fila[1:]) 
        
        if total_horas > UMBRAL_ESTANDAR:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
            
        print(f"{nombre:<22} | {total_horas:<16} | {clasificacion:<18}")
        
    print("="*65 + "\n")


def main():
    print("=== SISTEMA DE REGISTRO DE HORAS LABORALES ===")
    matriz_horas = []
    DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    # Captura de datos para los 4 recursos
    for i in range(4):
        print(f"\n--- Registro del Recurso #{i+1} ---")
        nombre = input("Ingrese el nombre del empleado: ").strip()
        
        fila_empleado = [nombre]
        
        # Captura de horas por cada día de la semana
        for dia in DIAS:
            while True:
                try:
                    horas = float(input(f"  Horas trabajadas el {dia}: "))
                    if horas >= 0:
                        fila_empleado.append(horas)
                        break
                    else:
                        print("  [Error] Las horas no pueden ser negativas.")
                except ValueError:
                    print("  [Error] Por favor, ingrese un valor numérico válido.")
                    
        matriz_horas.append(fila_empleado)
    
    # Llamado al módulo de procesamiento con la matriz construida
    procesar_jornadas(matriz_horas)


if __name__ == "__main__":
    main()