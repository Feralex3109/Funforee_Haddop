#!/usr/bin/env python3
import sys

estado_anterior = None
total = 0

for linea in sys.stdin:
    linea = linea.strip()

    if not linea:
        continue

    estado, cantidad = linea.rsplit("\t", 1)
    cantidad = int(cantidad)

    if estado_anterior == estado:
        total += cantidad
    else:
        if estado_anterior is not None:
            print(f"{estado_anterior}\t{total}")

        estado_anterior = estado
        total = cantidad

if estado_anterior is not None:
    print(f"{estado_anterior}\t{total}")
