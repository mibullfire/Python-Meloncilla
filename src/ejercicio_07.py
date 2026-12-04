"""
Ejercicio 7

Dadas las siguientes funciones indique qué muestra por consola la sentencia print
especificada más abajo.

Escribe en cada variable respuesta_X, como cadena, lo que muestra el print
(por ejemplo: respuesta_a = "{1: 2, 3: 4}"), o "ERROR" si da error.
"""
from collections import Counter


def f1(s1, s2):
    c = Counter(s1 - s2)
    c.update(s1 & s2)
    c.update([2])
    return c


def f2(lst, fa, fb):
    d = {}
    for e in lst:
        if fa(e):
            d[e] = fb(e)
    return d


def f3(d1, d2):
    r = []
    for k1, k2 in zip(sorted(d1), sorted(d2)):
        r.append((k1, d2[k2]))
    return r


# a) print(f1({1, 2, 3}, {2, 3, 4}))
respuesta_a = None

# b) print(f2(range(1, 6), fa=lambda x: x % 2 != 0, fb=lambda x: x ** 2))
respuesta_b = None

# c) print(f3({3: 'a', 1: 'b'}, {2: 'x', 4: 'y'}))
respuesta_c = None
