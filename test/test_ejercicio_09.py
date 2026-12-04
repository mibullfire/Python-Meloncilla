"""Ejercicio 9: imprime tu respuesta (variables respuesta_X de ejercicio_09_13.py) y lo que muestra realmente el print."""
from comun import titulo, mostrar, lo_que_muestra
import ejercicio_09_13 as ej

titulo("Ejercicio 9")
mostrar("a) print(f1({'b': 2, 'a': 1, 'c': 3}, [10, 30, 20, 40]))",
        lambda: ej.respuesta_9a, lo_que_muestra("f1({'b': 2, 'a': 1, 'c': 3}, [10, 30, 20, 40])", vars(ej)))
mostrar('b) print(f2(2003, z=2001))',
        lambda: ej.respuesta_9b, lo_que_muestra('f2(2003, z=2001)', vars(ej)))
mostrar('c) print(f3({"a", "b", "c"}, {"b", "k", "o"}))',
        lambda: ej.respuesta_9c, lo_que_muestra('f3({"a", "b", "c"}, {"b", "k", "o"})', vars(ej)))
