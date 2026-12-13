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

        respaldo = fila[6].strip()

        if respaldo:
            print(f"{respaldo}\t1")

    except (ValueError, IndexError):
        continue
