#!/usr/bin/env python3

import sys

suma_tiempos = 0
total_registros = 0

for linea in sys.stdin:
    try:
        clave, tiempo = linea.strip().split("\t")

        if clave == "tiempo_respuesta":
            suma_tiempos += int(tiempo)
            total_registros += 1

    except (ValueError, IndexError):
        continue

if total_registros > 0:
    promedio = suma_tiempos / total_registros

    print(f"Total_solicitudes\t{total_registros}")
    print(f"Suma_tiempos_dias\t{suma_tiempos}")
    print(f"Promedio_dias\t{promedio:.2f}")
