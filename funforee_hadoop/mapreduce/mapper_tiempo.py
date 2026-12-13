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

        tiempo = int(fila[4].strip())

        if tiempo >= 0:
            print(f"tiempo_respuesta\t{tiempo}")

    except (ValueError, IndexError):
        continue
