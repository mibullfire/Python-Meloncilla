"""Ejercicio 4: imprime tu respuesta (variables respuesta_X de ejercicio_04.py) y el valor real de cada expresión."""
from comun import titulo, mostrar, valor_de
import ejercicio_04 as ej

titulo("Ejercicio 4")
print("d =", ej.d)
mostrar('a) d["rojo"][0][1]',
        lambda: ej.respuesta_a, valor_de('d["rojo"][0][1]', {'d': ej.d}))
mostrar('b) min(d["azul"])',
        lambda: ej.respuesta_b, valor_de('min(d["azul"])', {'d': ej.d}))
mostrar('c) sum(b for _, b in d.items())',
        lambda: ej.respuesta_c, valor_de('sum(b for _, b in d.items())', {'d': ej.d}))
mostrar('d) sorted((k, v[0]) for k, v in d.items() if len(v) > 1)',
        lambda: ej.respuesta_d, valor_de('sorted((k, v[0]) for k, v in d.items() if len(v) > 1)', {'d': ej.d}))
