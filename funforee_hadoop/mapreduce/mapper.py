#!/usr/bin/env python3
import sys
import csv

for linea in sys.stdin:
    try:
        fila = next(csv.reader([linea]))

        if fila[0].strip().lstrip('\ufeff') == "ID_Registro":
            continue

        if len(fila) != 8:
            continue

        tipo_poblacion = fila[2].strip()

        if tipo_poblacion:
            print(f"{tipo_poblacion}\t1")

    except (ValueError, IndexError):
        continue
