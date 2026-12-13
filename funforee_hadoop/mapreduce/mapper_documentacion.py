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

        estado = fila[5].strip()

        if estado:
            print(f"{estado}\t1")

    except (ValueError, IndexError):
        continue
