# =========================================================
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN (UNAD)
# FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 5: REGISTRO Y CLASIFICACIÓN DE HORAS DE TRABAJO
# =========================================================

def procesar_jornada_laboral(equipo):
    print('=' * 65)
    print('      INFORME DE JORNADA LABORAL Y HORAS TRABAJADAS')
    print('=' * 65)
    print(f'{"Nombre del Recurso":<22} | {"Total Horas":<12} | {"Clasificación":<15}')
    print('-' * 65)

    for persona in equipo:
        nombre = persona[0]
        horas_dias = persona[1:]  # Extrae horas de Lunes a Viernes
        total_horas = sum(horas_dias)

        # Evaluar si excede 40 horas
        if total_horas > 40:
            clasificacion = 'Sobretiempo'
        else:
            clasificacion = 'Horario estándar'

        print(f'{nombre:<22} | {total_horas:<12} | {clasificacion:<15}')

    print('=' * 65)


# Datos de entrada (Matriz con 4 recursos)
matriz_equipo = [
    ['Carlos Mendoza', 8, 9, 8, 9, 8],
    ['Ana María Gómez', 8, 8, 7, 8, 8],
    ['Luis Fernando Ríos', 9, 9, 9, 8, 9],
    ['Sofia Benítez', 8, 8, 8, 8, 8]
]

if __name__ == '__main__':
    procesar_jornada_laboral(matriz_equipo)

