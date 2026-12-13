#!/usr/bin/env python3

import sys

acceso_actual = None
total = 0

for linea in sys.stdin:
    try:
        acceso, cantidad = linea.strip().split("\t")
        cantidad = int(cantidad)

        if acceso == acceso_actual:
            total += cantidad
        else:
            if acceso_actual is not None:
                print(f"{acceso_actual}\t{total}")

            acceso_actual = acceso
            total = cantidad

    except (ValueError, IndexError):
        continue

if acceso_actual is not None:
    print(f"{acceso_actual}\t{total}")
