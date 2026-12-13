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

        acceso = fila[7].strip()

        if acceso:
            print(f"{acceso}\t1")

    except (ValueError, IndexError):
        continue
