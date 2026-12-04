"""Ejercicio 7: imprime tu respuesta (variables respuesta_X de ejercicio_07.py) y lo que muestra realmente el print."""
from comun import titulo, mostrar, lo_que_muestra
import ejercicio_07 as ej

titulo("Ejercicio 7")
mostrar('a) print(f1({1, 2, 3}, {2, 3, 4}))',
        lambda: ej.respuesta_a, lo_que_muestra('f1({1, 2, 3}, {2, 3, 4})', vars(ej)))
mostrar('b) print(f2(range(1, 6), fa=lambda x: x % 2 != 0, fb=lambda x: x ** 2))',
        lambda: ej.respuesta_b, lo_que_muestra('f2(range(1, 6), fa=lambda x: x % 2 != 0, fb=lambda x: x ** 2)', vars(ej)))
mostrar("c) print(f3({3: 'a', 1: 'b'}, {2: 'x', 4: 'y'}))",
        lambda: ej.respuesta_c, lo_que_muestra("f3({3: 'a', 1: 'b'}, {2: 'x', 4: 'y'})", vars(ej)))
