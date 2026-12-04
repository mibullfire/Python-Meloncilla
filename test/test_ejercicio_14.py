"""Ejercicio 14: imprime tu respuesta (variables respuesta_X de ejercicio_14.py) y el valor real de cada expresión."""
from comun import titulo, mostrar, valor_de
import ejercicio_14 as ej

titulo("Ejercicio 14")
print("d =", ej.d)
mostrar('a) d[0] + d[1]',
        lambda: ej.respuesta_a, valor_de('d[0] + d[1]', {'d': ej.d}))
mostrar('b) max(d)',
        lambda: ej.respuesta_b, valor_de('max(d)', {'d': ej.d}))
mostrar('c) sum(a for a, _ in d.items())',
        lambda: ej.respuesta_c, valor_de('sum(a for a, _ in d.items())', {'d': ej.d}))
mostrar('d) sorted((a, b) for a, b in d.items() if b > 4)',
        lambda: ej.respuesta_d, valor_de('sorted((a, b) for a, b in d.items() if b > 4)', {'d': ej.d}))
