#!/usr/bin/env python3
import sys

programa_anterior = None
total = 0

for linea in sys.stdin:
    linea = linea.strip()

    if not linea:
        continue

    programa, cantidad = linea.rsplit("\t", 1)
    cantidad = int(cantidad)

    if programa_anterior == programa:
        total += cantidad
    else:
        if programa_anterior is not None:
            print(f"{programa_anterior}\t{total}")

        programa_anterior = programa
        total = cantidad

if programa_anterior is not None:
    print(f"{programa_anterior}\t{total}")
