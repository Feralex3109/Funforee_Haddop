#!/usr/bin/env python3
import sys

respaldo_anterior = None
total = 0

for linea in sys.stdin:
    linea = linea.strip()

    if not linea:
        continue

    respaldo, cantidad = linea.rsplit("\t", 1)
    cantidad = int(cantidad)

    if respaldo_anterior == respaldo:
        total += cantidad
    else:
        if respaldo_anterior is not None:
            print(f"{respaldo_anterior}\t{total}")

        respaldo_anterior = respaldo
        total = cantidad

if respaldo_anterior is not None:
    print(f"{respaldo_anterior}\t{total}")
