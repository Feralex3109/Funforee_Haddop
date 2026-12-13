#!/usr/bin/env python3
import sys

tipo_anterior = None
total = 0

for linea in sys.stdin:
    linea = linea.strip()

    if not linea:
        continue

    tipo, cantidad = linea.rsplit("\t", 1)
    cantidad = int(cantidad)

    if tipo_anterior == tipo:
        total += cantidad
    else:
        if tipo_anterior is not None:
            print(f"{tipo_anterior}\t{total}")

        tipo_anterior = tipo
        total = cantidad

if tipo_anterior is not None:
    print(f"{tipo_anterior}\t{total}")
