"""
Ejercicios 17 y 20 (comparten las mismas funciones)

Dadas las siguientes funciones indique qué muestra por consola la sentencia print
especificada más abajo.

Escribe en cada variable respuesta_X, como cadena, lo que muestra el print
(por ejemplo: respuesta_a = "{1: 2, 3: 4}"), o "ERROR" si da error.
"""


def f1(lista, fa, fb):
    r = list()
    for ele in lista:
        if fa(ele):
            r.append(fb(ele))
    return r


def f2(s1, s2):
    res = set()
    if len(s1) % 2 == 0:
        res = s1 & s2
    if len(s2) % 2 == 0:
        res = res | (s2 - s1)
    return res


def f3(d, n=3, b=True):
    r = dict()
    for x in d:
        if (x % 2 == 0) != b:
            r[d[x]] = x
    return sorted(r.items())[:n]


# ---------------- Ejercicio 17 ----------------

# a) print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 == 0))
respuesta_17a = None

# b) print(f2({'a', 'b'}, {'b', 'c', 'd'}))
respuesta_17b = None

# c) print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=False))
respuesta_17c = None


# ---------------- Ejercicio 20 ----------------

# a) print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 != 0))
respuesta_20a = None

# b) print(f2({'b', 'c', 'd'}, {'a', 'b'}))
respuesta_20b = None

# c) print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=True))
respuesta_20c = None
