"""Sesgo de selección de rachas: cálculo propio y reproducible (solo biblioteca estándar).

1. Enumera los 8 resultados de tres volados y promedia, entre las secuencias con al menos
   una cara en los dos primeros, la proporción de caras que siguen a una cara (5/12, no 1/2).
2. Simula 100,000 secuencias de 100 tiros de un tirador sin racha al 50 % (semilla 2026) y
   promedia la proporción de aciertos tras tres aciertos y tras tres fallos, como en el
   experimento de Cornell de 1985.

Ejecutar: python ejemplos/mano-caliente/sesgo_rachas.py  (tarda unos segundos)
No reproduce el reanálisis de Miller y Sanjurjo; solo el punto de comparación sin racha.
"""
import itertools
import random
from fractions import Fraction


def tres_volados():
    filas, total, validas = [], Fraction(0), 0
    for s in itertools.product('AS', repeat=3):  # A = águila (cara), S = sol
        tras = [s[i + 1] for i in range(2) if s[i] == 'A']
        if tras:
            prop = Fraction(tras.count('A'), len(tras))
            total += prop
            validas += 1
        else:
            prop = None
        filas.append((''.join(s), prop))
    return filas, total / validas


def tiros(n=100, k=3, p=0.5, reps=100_000, semilla=2026):
    rnd = random.Random(semilla)
    sa = sf = 0.0
    m = 0
    for _ in range(reps):
        s = [rnd.random() < p for _ in range(n)]
        tras_a = [s[i] for i in range(k, n) if all(s[i - j - 1] for j in range(k))]
        tras_f = [s[i] for i in range(k, n) if not any(s[i - j - 1] for j in range(k))]
        if tras_a and tras_f:
            sa += sum(tras_a) / len(tras_a)
            sf += sum(tras_f) / len(tras_f)
            m += 1
    return sa / m, sf / m, m


if __name__ == '__main__':
    filas, esperado = tres_volados()
    print('| Secuencia | Caras que siguen a una cara |\n|---|---|')
    for s, prop in filas:
        print(f'| {s} | {"—" if prop is None else prop} |')
    print(f'\nPromedio entre las 6 secuencias que cuentan: {esperado} = {float(esperado):.3f}')
    a, f, m = tiros()
    print(f'100 tiros al 50 %, sin racha ({m} secuencias): tras 3 aciertos {a:.3f}, tras 3 fallos {f:.3f}, '
          f'diferencia {100 * (a - f):+.1f} puntos')
