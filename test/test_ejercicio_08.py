"""Ejercicio 8: imprime tu respuesta (variables respuesta_X de ejercicio_08.py) y el valor real de cada expresión."""
from comun import titulo, mostrar, valor_de
import ejercicio_08 as ej

titulo("Ejercicio 8")
print("d =", ej.d)
mostrar('a) d["ana"][0][1]',
        lambda: ej.respuesta_a, valor_de('d["ana"][0][1]', {'d': ej.d}))
mostrar('b) max(d["eva"])',
        lambda: ej.respuesta_b, valor_de('max(d["eva"])', {'d': ej.d}))
mostrar('c) sum(b for _, b in d.items())',
        lambda: ej.respuesta_c, valor_de('sum(b for _, b in d.items())', {'d': ej.d}))
mostrar('d) sorted((k, v[0]) for k, v in d.items() if len(v) > 1)',
        lambda: ej.respuesta_d, valor_de('sorted((k, v[0]) for k, v in d.items() if len(v) > 1)', {'d': ej.d}))
