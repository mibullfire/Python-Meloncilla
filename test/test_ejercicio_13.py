"""Ejercicio 13: imprime tu respuesta (variables respuesta_X de ejercicio_09_13.py) y lo que muestra realmente el print."""
from comun import titulo, mostrar, lo_que_muestra
import ejercicio_09_13 as ej

titulo("Ejercicio 13")
mostrar("a) print(f1([10, 30, 20, 40], {'b': 2, 'a': 1, 'c': 3}))",
        lambda: ej.respuesta_13a, lo_que_muestra("f1([10, 30, 20, 40], {'b': 2, 'a': 1, 'c': 3})", vars(ej)))
mostrar('b) print(f2(2003))',
        lambda: ej.respuesta_13b, lo_que_muestra('f2(2003)', vars(ej)))
mostrar('c) print(f3({"a", "b", "c"}, {"b", "k"}))',
        lambda: ej.respuesta_13c, lo_que_muestra('f3({"a", "b", "c"}, {"b", "k"})', vars(ej)))
