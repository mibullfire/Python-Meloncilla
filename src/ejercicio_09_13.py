"""
Ejercicios 9 y 13 (comparten las mismas funciones)

Dadas las siguientes funciones indique qué muestra por consola la sentencia print
especificada en cada uno de los apartados.

Escribe en cada variable respuesta_X, como cadena, lo que muestra el print
(por ejemplo: respuesta_a = "{1: 2, 3: 4}"), o "ERROR" si da error.
"""
from collections import Counter


def f1(it1, it2):
    r = []
    it1, it2 = sorted(it1), sorted(it2)
    for t in zip(it1, it2):
        r.append(t[1])
    return r[:2]


def f2(x, y=2006, z=2005):
    d = dict(enumerate(range(x, y)))
    c = Counter()
    c.update(d)
    c.update([y, z])
    return c


def f3(s1, s2):
    res = set()
    if len(s1) > len(s2):
        res = s1 - s2
    else:
        res = s1 & s2
    return res


# ---------------- Ejercicio 9 ----------------

# a) print(f1({'b': 2, 'a': 1, 'c': 3}, [10, 30, 20, 40]))
respuesta_9a = None

# b) print(f2(2003, z=2001))
respuesta_9b = None

# c) print(f3({"a", "b", "c"}, {"b", "k", "o"}))
respuesta_9c = None


# ---------------- Ejercicio 13 ----------------

# a) print(f1([10, 30, 20, 40], {'b': 2, 'a': 1, 'c': 3}))
respuesta_13a = None

# b) print(f2(2003))
respuesta_13b = None

# c) print(f3({"a", "b", "c"}, {"b", "k"}))
respuesta_13c = None
